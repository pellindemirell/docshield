"""Source probes for the native vendor recipe (no native toolchain required)."""
import json
from pathlib import Path
import struct
import tempfile
import unittest

from build_ocr_vendor import LOCK_FILE, assert_x64_pe, parse_dlls


class VendorRecipeTests(unittest.TestCase):
    def test_pins_are_full_length_and_https(self):
        lock = json.loads(LOCK_FILE.read_text(encoding="utf-8"))
        for source in lock["sources"].values():
            self.assertRegex(source["commit"], r"^[a-f0-9]{40}$")
            self.assertTrue(source["repository"].startswith("https://github.com/"))
        for artifact in lock["downloads"].values():
            self.assertRegex(artifact["sha256"], r"^[a-f0-9]{64}$")
            self.assertTrue(artifact["url"].startswith("https://"))

    def test_reject_non_system_and_network_imports(self):
        payload = "    KERNEL32.dll\n    api-ms-win-crt-runtime-l1-1-0.dll\n"
        self.assertEqual(parse_dlls(payload), ["api-ms-win-crt-runtime-l1-1-0.dll", "kernel32.dll"])
        for dll in ("VCRUNTIME140.dll", "libcurl-4.dll", "WS2_32.dll"):
            with self.subTest(dll=dll), self.assertRaises(ValueError):
                parse_dlls(payload + f"    {dll}\n")

    def test_x64_pe_header(self):
        with tempfile.TemporaryDirectory() as temp:
            f = Path(temp) / "fixture.exe"
            header = bytearray(0x90)
            header[:2] = b"MZ"
            struct.pack_into("<I", header, 0x3C, 0x80)
            header[0x80:0x84] = b"PE\0\0"
            struct.pack_into("<H", header, 0x84, 0x8664)
            f.write_bytes(header)
            assert_x64_pe(f)
            struct.pack_into("<H", header, 0x84, 0x14C)
            f.write_bytes(header)
            with self.assertRaises(ValueError):
                assert_x64_pe(f)
