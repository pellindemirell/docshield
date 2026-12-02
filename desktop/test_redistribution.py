import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import redistribution as notices


class RuntimeNoticeTests(unittest.TestCase):
    def test_inventory_rejects_missing_notices_and_hashes_present_notice(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            metadata = root / "example-1.0.dist-info"
            metadata.mkdir()
            (metadata / "METADATA").write_text("Name: example\nVersion: 1.0\nLicense-Expression: MIT\n", encoding="utf-8")
            (metadata / "RECORD").write_text("example-1.0.dist-info/LICENSE,,\n", encoding="utf-8")
            output = root / "inventory.json"
            with self.assertRaisesRegex(RuntimeError, "No bundled license notice"):
                notices.write_license_inventory(root, output)
            license_file = metadata / "LICENSE"
            license_file.write_bytes(b"upstream license")
            notices.write_license_inventory(root, output)
            record = json.loads(output.read_text(encoding="utf-8"))["distributions"][0]
            self.assertEqual(record["notice_sha256"]["example-1.0.dist-info/LICENSE"], hashlib.sha256(license_file.read_bytes()).hexdigest())

    def test_fetch_notice_requires_expected_content(self):
        expected = hashlib.sha256(b"example").hexdigest()
        with patch.object(notices, "urlopen", return_value=io.BytesIO(b"example")):
            self.assertEqual(notices.fetch_notice("LICENSE", expected), b"example")
        with patch.object(notices, "urlopen", return_value=io.BytesIO(b"changed")):
            with self.assertRaisesRegex(RuntimeError, "verification failed"):
                notices.fetch_notice("LICENSE", expected)

    def test_notices_match_installed_versions_and_are_kept_with_package(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            packages, destination = root / "packages", root / "third-party"

            def install(name, version):
                directory = packages / f"{name}-{version}.dist-info"
                directory.mkdir(parents=True)
                (directory / "METADATA").write_text(f"Name: {name}\nVersion: {version}\n", encoding="utf-8")

            install("streamlit", notices.PACKAGE_VERSIONS["streamlit"])
            with patch.object(notices, "fetch_notice", return_value=b"test data") as fetch:
                with self.assertRaisesRegex(RuntimeError, "certifi"):
                    notices.add_runtime_notices(packages, destination)
                fetch.assert_not_called()
                install("certifi", notices.PACKAGE_VERSIONS["certifi"])
                notices.add_runtime_notices(packages, destination)
                self.assertEqual(fetch.call_count, 2)
            self.assertEqual((destination / "streamlit" / "NOTICES").read_bytes(), b"test data")
            self.assertIn(notices.STREAMLIT_COMMIT, (destination / "streamlit" / "SOURCE.txt").read_text(encoding="utf-8"))
            self.assertIn(notices._CERTIFI_SHA256, (destination / "certifi" / "SOURCE.txt").read_text(encoding="utf-8"))
