"""Unit checks for the new packaging code; never a substitute for Windows acceptance."""
import json
from pathlib import Path
import socket
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile

import build_windows as builder
import launcher


class DesktopTests(unittest.TestCase):
    def test_package_layout_and_loopback_only(self):
        with tempfile.TemporaryDirectory() as temp:
            directory = Path(temp)
            runtime, app, ocr, tessdata = launcher.packaged_paths(directory)
            self.assertEqual(runtime, directory / "runtime" / "python.exe")
            self.assertEqual(app, directory / "app" / "app.py")
            with patch.dict(launcher.os.environ, {
                "STREAMLIT_SERVER_ADDRESS": "0.0.0.0", "PYTHONPATH": "foreign",
                "DOCSHIELD_MODE": "demo", "TESSDATA_PREFIX": "foreign",
            }):
                env = launcher.packaged_env(ocr, tessdata)
            self.assertNotIn("STREAMLIT_SERVER_ADDRESS", env)
            self.assertNotIn("PYTHONPATH", env)
            self.assertEqual(env["DOCSHIELD_MODE"], "local")
            self.assertEqual(env["DOCSHIELD_TESSERACT_CMD"], str(ocr))
            self.assertEqual((app.parent / env["TESSDATA_PREFIX"]).resolve(), tessdata.resolve())
            self.assertEqual(launcher.ADDRESS, "127.0.0.1")
            with socket.socket() as occupied:
                occupied.bind((launcher.ADDRESS, 0))
                self.assertNotEqual(launcher.available_port(), occupied.getsockname()[1])

    def test_digest_must_match(self):
        with tempfile.TemporaryDirectory() as temp:
            probe = Path(temp) / "probe"
            probe.write_bytes(b"abc")
            self.assertEqual(builder.require_digest(
                probe, "BA7816BF8F01CFEA414140DE5DAE2223B00361A396177A9CB410FF61F20015AD"
            ), builder.digest(probe))
            with self.assertRaises(ValueError):
                builder.require_digest(probe, "0" * 64)

    def test_rejects_unsafe_vendor_members(self):
        names = ["../escape", "dir/../escape", r"abc\escape", "C:/escape", "x/COM1.txt", "x/a. "]
        for name in names:
            with self.subTest(name=name), tempfile.TemporaryDirectory() as temp:
                directory = Path(temp)
                archive = directory / "fixture.zip"
                with ZipFile(archive, "w") as z:
                    z.writestr(name.replace(chr(92), "/"), "")
                if chr(92) in name:
                    # zipfile's writer may canonicalize separators; keep the fixture byte-exact.
                    original = name.replace(chr(92), "/").encode("ascii")
                    archive.write_bytes(archive.read_bytes().replace(original, name.encode("ascii")))
                with self.assertRaises(ValueError):
                    builder.extract_vendor(archive, directory / "out")

    def test_copies_only_declared_tracked_application_inputs(self):
        with tempfile.TemporaryDirectory() as temp:
            app = Path(temp)
            builder.copy_tracked(app)
            self.assertTrue((app / "app.py").is_file())
            self.assertTrue((app / "src/ui/editor_assets/editor.js").is_file())
            self.assertTrue((app / "data/sample/public/sample-01.png").is_file())
            self.assertTrue((app / ".streamlit/config.toml").is_file())
            self.assertFalse((app / ".git").exists())
            self.assertFalse((app / "data/recall-v1").exists())
            self.assertFalse((app / "data/sample/fixtures").exists())
            manifest = json.loads((app / "data/sample/manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(len(manifest["samples"]), 5)
            self.assertTrue(all(sample["public"] is True for sample in manifest["samples"]))
            self.assertFalse((app / "assets/promo").exists())


if __name__ == "__main__":
    unittest.main()
