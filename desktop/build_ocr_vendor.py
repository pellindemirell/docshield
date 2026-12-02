"""Build the pinned minimal OCR candidate on Windows x64; never publish it."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile

from build_windows import digest, require_digest


LOCK_FILE = Path(__file__).with_name("ocr_vendor_lock.json")
TRIPLET = "x64-windows-static"
WINDOWS_DLLS = frozenset({
    "advapi32.dll", "bcrypt.dll", "crypt32.dll", "gdi32.dll", "kernel32.dll",
    "ole32.dll", "oleaut32.dll", "shell32.dll", "shlwapi.dll", "user32.dll",
    "ucrtbase.dll", "version.dll",
})


def command(*argv, **kwargs):
    return subprocess.run([str(arg) for arg in argv], check=True, **kwargs)


def clone_pinned(record, target):
    target.mkdir()
    command("git", "init", "-q", target)
    command("git", "-C", target, "fetch", "--depth=1", "--no-tags", record["repository"], record["commit"])
    command("git", "-C", target, "checkout", "--detach", "FETCH_HEAD")
    actual = command("git", "-C", target, "rev-parse", "HEAD", capture_output=True, text=True).stdout.strip()
    if actual != record["commit"]:
        raise RuntimeError(f"Unexpected revision for {target.name}")


def fetch_verified(record, target):
    command("curl.exe", "--fail", "--show-error", "--silent", "--location",
            "--proto", "=https", "--max-time", "180", record["url"], "--output", target)
    require_digest(target, record["sha256"])


def assert_x64_pe(path):
    with path.open("rb") as executable:
        if executable.read(2) != b"MZ":
            raise ValueError("Not an MZ executable")
        executable.seek(0x3C)
        offset, = struct.unpack("<I", executable.read(4))
        executable.seek(offset)
        if executable.read(4) != b"PE\0\0" or executable.read(2) != b"\x64\x86":
            raise ValueError("Not a Windows x64 PE executable")


def parse_dlls(dump):
    dependencies = sorted(set(n.casefold() for n in re.findall(r"^\s*([A-Za-z0-9_.-]+\.dll)\s*$", dump, re.M | re.I)))
    if not dependencies or "kernel32.dll" not in dependencies:
        raise ValueError("No credible dependency listing from dumpbin")
    forbidden = [
        name for name in dependencies
        if name not in WINDOWS_DLLS and not name.startswith(("api-ms-win-crt-", "api-ms-win-core-"))
    ]
    if forbidden:
        raise ValueError(f"Unexpected non-system or networking DLLs: {forbidden}")
    return dependencies


def configure(source, build, install, vcpkg, settings):
    generator = os.environ.get("CMAKE_GENERATOR")
    selection = ("-G", generator) if generator else ()
    platform = ("-A", "x64") if not generator or generator.startswith("Visual Studio ") else ()
    command("cmake", *selection, "-S", source, "-B", build, *platform,
            "-DCMAKE_BUILD_TYPE=Release",
            f"-DCMAKE_TOOLCHAIN_FILE={vcpkg / 'scripts/buildsystems/vcpkg.cmake'}",
            f"-DVCPKG_TARGET_TRIPLET={TRIPLET}", "-DVCPKG_MANIFEST_MODE=OFF",
            # Leptonica supports CMake 3.10; opt in to the runtime selection policy there as well.
            "-DCMAKE_POLICY_DEFAULT_CMP0091=NEW",
            "-DCMAKE_MSVC_RUNTIME_LIBRARY=MultiThreaded$<$<CONFIG:Debug>:Debug>",
            f"-DCMAKE_INSTALL_PREFIX={install}",
            *[f"-D{name}={value}" for name, value in settings.items()])
    command("cmake", "--build", build, "--config", "Release", "--target", "install", "--parallel", "2")


def archive(output, dumpbin, scratch):
    lock = json.loads(LOCK_FILE.read_text(encoding="utf-8"))
    src = lock["sources"]
    for name, entry in src.items():
        clone_pinned(entry, scratch / name)
    vcpkg = scratch / "vcpkg"
    # cmd runs the official pinned Windows bootstrap; no global integration or admin setup.
    command("cmd.exe", "/d", "/c", "bootstrap-vcpkg.bat", "-disableMetrics", cwd=vcpkg)
    command(vcpkg / "vcpkg.exe", "install", f"libpng:{TRIPLET}", f"zlib:{TRIPLET}", "--disable-metrics", cwd=vcpkg)
    packages = vcpkg / "installed" / TRIPLET / "share"
    lep = scratch / "leptonica-install"
    configure(scratch / "leptonica", scratch / "lep-build", lep, vcpkg, {
        "BUILD_SHARED_LIBS": "OFF", "BUILD_PROG": "OFF", "SW_BUILD": "OFF", "STRICT_CONF": "ON",
        "ENABLE_ZLIB": "ON", "ENABLE_PNG": "ON", "ENABLE_TIFF": "OFF", "ENABLE_JPEG": "OFF",
        "ENABLE_GIF": "OFF", "ENABLE_WEBP": "OFF", "ENABLE_OPENJPEG": "OFF",
    })
    tess = scratch / "tess-install"
    configure(scratch / "tesseract", scratch / "tess-build", tess, vcpkg, {
        "CMAKE_PREFIX_PATH": lep, "BUILD_SHARED_LIBS": "OFF", "WIN32_MT_BUILD": "ON",
        "BUILD_TRAINING_TOOLS": "OFF", "BUILD_TESTS": "OFF", "ENABLE_NATIVE": "OFF",
        "OPENMP_BUILD": "OFF", "GRAPHICS_DISABLED": "ON", "USE_SYSTEM_ICU": "OFF",
        "DISABLE_ARCHIVE": "ON", "DISABLE_CURL": "ON", "DISABLE_TIFF": "ON",
        "INSTALL_CONFIGS": "ON",
    })

    exe = tess / "bin/tesseract.exe"
    assert_x64_pe(exe)
    inspection = command(dumpbin, "/DEPENDENTS", exe, capture_output=True, text=True).stdout
    deps = parse_dlls(inspection)
    (output / "tesseract-pe-dependencies.txt").write_text(inspection, encoding="utf-8")
    root = scratch / "vendor"
    tessdata = root / "tessdata"
    licenses = root / "licenses"
    tessdata.mkdir(parents=True)
    licenses.mkdir()
    shutil.copyfile(exe, root / "tesseract.exe")
    for base in (scratch / "tesseract" / "tessdata", tess / "share/tessdata"):
        for subdirectory in ("configs", "tessconfigs"):
            if (base / subdirectory).is_dir():
                shutil.copytree(base / subdirectory, tessdata / subdirectory, dirs_exist_ok=True)
    for key in ("eng.traineddata", "tur.traineddata"):
        fetch_verified(lock["downloads"][key], tessdata / key)
    fetch_verified(lock["downloads"]["tessdata-license.txt"], licenses / "tessdata-fast-LICENSE.txt")
    for name, license_name in (("tesseract", "LICENSE"), ("leptonica", "leptonica-license.txt")):
        shutil.copyfile(scratch / name / license_name, licenses / f"{name}-LICENSE.txt")
    notice = scratch / "tesseract" / "NOTICE"
    if notice.is_file():
        shutil.copyfile(notice, licenses / "tesseract-NOTICE.txt")
    for port in src["vcpkg"]["ports"]:
        shutil.copyfile(packages / port / "copyright", licenses / f"{port}-copyright.txt")
        shutil.copyfile(packages / port / "vcpkg.spdx.json", licenses / f"{port}-vcpkg.spdx.json")
    shutil.copyfile(LOCK_FILE, root / "vendor-lock.json")
    version = command(root / "tesseract.exe", "--version", capture_output=True, text=True).stdout
    if not version.splitlines()[0].startswith("tesseract " + src["tesseract"]["version"]):
        raise ValueError("Unexpected OCR engine version")
    listing = command(root / "tesseract.exe", "--tessdata-dir", tessdata, "--list-langs",
                      capture_output=True, text=True).stdout.splitlines()
    if not {"eng", "tur"}.issubset(set(listing)):
        raise ValueError("OCR language models were not recognized")
    inventory = {
        "origin": src["tesseract"]["repository"] + "@" + src["tesseract"]["commit"],
        "version": src["tesseract"]["version"], "source_and_license_review":
            "Candidate only: pinned sources and copied notices in licenses/; final redistribution review pending.",
        "configuration": "static x64, Leptonica PNG+zlib only; no curl, archive, OpenMP, TIFF or other image codecs",
        "system_imports": deps, "ocr_version_output": version,
        "files_sha256": {p.relative_to(root).as_posix(): digest(p) for p in sorted(root.rglob("*")) if p.is_file()},
    }
    rendered = json.dumps(inventory, ensure_ascii=False, indent=2) + "\n"
    (root / "vendor-inventory.json").write_text(rendered, encoding="utf-8")
    (output / "vendor-inventory.json").write_text(rendered, encoding="utf-8")
    zipped = output / "tesseract-5.5.5-win-x64-candidate.zip"
    with ZipFile(zipped, "x", ZIP_DEFLATED) as zip_file:
        for path in sorted(root.rglob("*")):
            if path.is_file():
                zip_file.write(path, path.relative_to(root).as_posix())
    (output / (zipped.name + ".sha256")).write_text(digest(zipped) + "  " + zipped.name + "\n", encoding="ascii")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--dumpbin", type=Path, required=True)
    args = parser.parse_args()
    if sys.platform != "win32" or sys.maxsize <= 2**32:
        parser.error("Windows x64 build host required")
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory(prefix="VeilnexaOCR-") as scratch:
        archive(output, args.dumpbin.resolve(strict=True), Path(scratch))


if __name__ == "__main__":
    main()
