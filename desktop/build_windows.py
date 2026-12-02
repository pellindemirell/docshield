"""Build a Windows x64 ZIP from a clean checkout and verified pinned vendor inputs."""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from zipfile import ZIP_DEFLATED, ZipFile

from redistribution import add_python_notices, add_runtime_notices, write_license_inventory


ROOT = Path(__file__).resolve().parents[1]
PRODUCT = "Veilnexa-Windows-x64"
PYTHON_VERSION = "3.13.14"
PYINSTALLER_VERSION = "6.16.0"
TRACKED_INPUTS = (
    "app.py", "src", "data/sample/manifest.json", "data/sample/public",
    "assets/favicon.svg", "assets/fonts", ".streamlit/config.toml",
)


def digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def require_digest(path: Path, expected: str) -> str:
    if not re.fullmatch(r"[a-fA-F0-9]{64}", expected) or digest(path) != expected.lower():
        raise ValueError(f"SHA-256 mismatch or invalid digest: {path.name}")
    return expected.lower()


def extract_vendor(archive: Path, target: Path) -> None:
    with ZipFile(archive) as source:
        seen = set()
        for member in source.infolist():
            # ZipInfo.filename normalizes Windows separators; validate the original entry name.
            name = member.orig_filename
            raw_parts = name.rstrip("/").split("/")
            if (
                not raw_parts
                or any(not part or part in (".", "..") or part[-1:] in (".", " ") for part in raw_parts)
                or any(character in name for character in '\\:<>"|?*')
                or any(re.match(r"^(CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])(?:\.|$)", part, re.I) for part in raw_parts)
                or stat.S_ISLNK(member.external_attr >> 16)
                or name.rstrip("/").casefold() in seen
            ):
                raise ValueError(f"Unsafe ZIP entry in {archive.name}")
            seen.add(name.rstrip("/").casefold())
        source.extractall(target)


def assert_vendor(ocr: Path) -> dict:
    for name in ("tesseract.exe", "tessdata/eng.traineddata", "tessdata/tur.traineddata", "vendor-inventory.json"):
        if not (ocr / name).is_file():
            raise ValueError(f"Missing vendor input: {name}")
    record = json.loads((ocr / "vendor-inventory.json").read_text(encoding="utf-8"))
    for key in ("origin", "version", "source_and_license_review"):
        if not isinstance(record.get(key), str) or not record[key].strip():
            raise ValueError(f"Vendor inventory requires nonempty {key}")
    notices = ocr / "licenses"
    if not notices.is_dir() or not any(path.is_file() for path in notices.rglob("*")):
        raise ValueError("Vendor licenses directory missing or empty")
    return record


def run(*args, **kwargs):
    return subprocess.run(args, check=True, **kwargs)


def copy_tracked(app: Path) -> None:
    result = run("git", "ls-files", "-z", "--", *TRACKED_INPUTS, cwd=ROOT, stdout=subprocess.PIPE)
    for entry in result.stdout.decode("utf-8").split("\0"):
        if not entry:
            continue
        relative = Path(entry)
        target = app / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        if (ROOT / relative).is_symlink():
            raise ValueError(f"Unexpected symlink in checkout: {relative}")
        shutil.copy2(ROOT / relative, target)
    manifest_file = app / "data/sample/manifest.json"
    manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    manifest["samples"] = [sample for sample in manifest["samples"] if sample.get("public") is True]
    for sample in manifest["samples"]:
        relative = Path(sample["image_path"])
        sample_root = manifest_file.parent.resolve()
        image = (sample_root / relative).resolve()
        if not image.is_relative_to(sample_root / "public") or not image.is_file():
            raise ValueError(f"Sample missing from public runtime assets: {sample['sample_id']}")
    manifest_file.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def copy_launcher_notices(destination: Path) -> None:
    distribution = importlib.metadata.distribution("pyinstaller")
    notices = [
        entry for entry in distribution.files or ()
        if any(part.lower() == "licenses" for part in entry.parts)
        or entry.name.lower().startswith(("license", "copying", "notice"))
    ]
    if not notices:
        raise RuntimeError("PyInstaller notices are missing from the build installation.")
    for entry in notices:
        source = distribution.locate_file(entry)
        if source.is_file():
            target = destination / Path(*entry.parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source, target)


def runtime_probe(runtime: Path, ocr: Path, app: Path) -> None:
    import launcher
    environment = launcher.packaged_env(ocr / "tesseract.exe", ocr / "tessdata")
    run(str(runtime / "python.exe"), "-X", "utf8", "-c",
        f"import sys, struct; import streamlit, pytesseract, numpy, PIL, pyarrow; "
        f"assert sys.version.split()[0] == {PYTHON_VERSION!r}; assert struct.calcsize('P') == 8",
        cwd=app, env=environment)
    result = run(str(ocr / "tesseract.exe"), "--list-langs", cwd=app, env=environment,
                 stdout=subprocess.PIPE, text=True, encoding="utf-8", errors="replace", timeout=30)
    if not {"tur", "eng"}.issubset(set(result.stdout.splitlines())):
        raise RuntimeError("Packaged Tesseract failed tur+eng probe with system PATH isolated")


def package(args) -> None:
    if os.name != "nt" or sys.version.split()[0] != PYTHON_VERSION or sys.maxsize <= 2**32:
        raise RuntimeError(f"Build requires Windows x64 and CPython {PYTHON_VERSION} x64.")
    if importlib.metadata.version("pyinstaller") != PYINSTALLER_VERSION:
        raise RuntimeError(f"Build requires PyInstaller {PYINSTALLER_VERSION}.")
    commit = run("git", "rev-parse", "HEAD", cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout.strip()
    state = run("git", "status", "--porcelain", cwd=ROOT, text=True, stdout=subprocess.PIPE).stdout
    if state.strip():
        raise RuntimeError("Build from a clean committed checkout; use an output directory outside it.")
    embedsum = require_digest(args.python_zip, args.python_sha256)
    ocrsum = require_digest(args.ocr_zip, args.ocr_sha256)

    with tempfile.TemporaryDirectory(prefix="VeilnexaBuild-") as scratch:
        scratch = Path(scratch)
        root = scratch / PRODUCT
        runtime, ocr, app = root / "runtime", root / "ocr", root / "app"
        for directory in (runtime, ocr, app):
            directory.mkdir(parents=True)
        extract_vendor(args.python_zip, runtime)
        extract_vendor(args.ocr_zip, ocr)
        vendor = assert_vendor(ocr)
        if not (runtime / "LICENSE.txt").is_file() or not (runtime / "python313.zip").is_file():
            raise RuntimeError("CPython embedded x64 distribution is incomplete.")
        (runtime / "python313._pth").write_text(
            "python313.zip\n.\npackages\n..\\app\n", encoding="ascii"
        )
        run(sys.executable, "-m", "pip", "--isolated", "install", "--disable-pip-version-check",
            "--only-binary=:all:", "--no-compile", "--target", str(runtime / "packages"),
            "--report", str(root / "PYTHON-DEPENDENCIES.json"), "-r", str(ROOT / "requirements.txt"),
            cwd=scratch)
        add_runtime_notices(runtime / "packages", root / "third-party")
        add_python_notices(root / "third-party")
        shutil.copyfile(ROOT / "desktop/THIRD-PARTY-TERMS.txt", root / "THIRD-PARTY-TERMS.txt")
        write_license_inventory(runtime / "packages", root / "LICENSE-INVENTORY.json")
        copy_tracked(app)
        shutil.copyfile(ROOT / "LICENSE", root / "LICENSE.txt")
        shutil.copyfile(ROOT / "desktop/README-Windows.txt", root / "README-Windows.txt")
        run(sys.executable, "-m", "PyInstaller", "--clean", "--noconfirm", "--noupx", "--onefile",
            "--console", "--name", "Veilnexa", "--distpath", str(root),
            "--workpath", str(scratch / "build"), "--specpath", str(scratch),
            str(ROOT / "desktop/launcher.py"), cwd=scratch)
        copy_launcher_notices(root / "third-party" / "pyinstaller")
        runtime_probe(runtime, ocr, app)
        (root / "BUILD.json").write_text(json.dumps({
            "source_commit": commit,
            "python_embedded_version": PYTHON_VERSION,
            "python_embedded_sha256": embedsum,
            "pyinstaller_version": PYINSTALLER_VERSION,
            "ocr_bundle_sha256": ocrsum,
            "ocr_vendor": vendor,
            "native_runtime_probe": "PASS",
            "clean_windows_browser_validation": "NOT RUN; see docs/WINDOWS-DESKTOP.md",
        }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        args.output.mkdir(parents=True, exist_ok=True)
        archive = args.output / f"{PRODUCT}.zip"
        sidecar = args.output / f"{PRODUCT}.zip.sha256"
        if archive.exists() or sidecar.exists():
            raise FileExistsError("Choose a new output directory; existing assets are never overwritten.")
        with ZipFile(archive, "x", compression=ZIP_DEFLATED) as target:
            for path in sorted(root.rglob("*")):
                if path.is_file() and path.suffix != ".pyc" and "__pycache__" not in path.parts:
                    target.write(path, PurePosixPath(PRODUCT, *path.relative_to(root).parts))
        sidecar.write_text(f"{digest(archive)}  {archive.name}\n", encoding="ascii")
        print(archive)
        print(sidecar)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--python-zip", type=Path, required=True)
    parser.add_argument("--python-sha256", required=True)
    parser.add_argument("--ocr-zip", type=Path, required=True)
    parser.add_argument("--ocr-sha256", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    package(args)


if __name__ == "__main__":
    main()
