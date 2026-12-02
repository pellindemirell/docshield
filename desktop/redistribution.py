"""Collect extra upstream notices that are not shipped in the runtime wheels."""
from __future__ import annotations

import hashlib
import importlib
import json
from importlib.metadata import distributions
from pathlib import Path
from urllib.request import urlopen


STREAMLIT_COMMIT = "89f84a3a8abf0ca28226ad902c945c854e4a763a"  # tag 1.67.0
_STREAMLIT_RAW = f"https://raw.githubusercontent.com/streamlit/streamlit/{STREAMLIT_COMMIT}"
STREAMLIT_NOTICES = {
    "LICENSE": "c95bae1d1ce0235ecccd3560b772ec1efb97f348a79f0fbe0a634f0c2ccefe2c",
    "NOTICES": "91b92f3f3ef6a69efc35f2975a5e9ef08bdcdb3d7ce5f1c11553afce02aeec73",
}
PACKAGE_VERSIONS = {"streamlit": "1.67.0", "certifi": "2026.11.20"}
_CERTIFI_SOURCE = (
    "https://files.pythonhosted.org/packages/51/33/4cd27639502f010084bcef7a2036391dd637439901341ce1a530f36f6e51/"
    "certifi-2026.11.20.tar.gz"
)
_CERTIFI_SHA256 = "af1cb240a8133f105aa52684a3a3258339d7f2fd0bd4e2812698ff5cf5588c4e"
_MAX_NOTICE_BYTES = 2 * 1024 * 1024


def fetch_verified(url: str, expected: str) -> bytes:
    with urlopen(url, timeout=30) as response:
        data = response.read(_MAX_NOTICE_BYTES + 1)
    if len(data) > _MAX_NOTICE_BYTES or hashlib.sha256(data).hexdigest() != expected:
        raise RuntimeError(f"Upstream notice verification failed: {url}")
    return data


def fetch_notice(name: str, expected: str) -> bytes:
    return fetch_verified(f"{_STREAMLIT_RAW}/{name}", expected)


def add_python_notices(destination: Path) -> None:
    lock = json.loads(Path(__file__).with_name("python_native_notices.json").read_text(encoding="utf-8"))
    python_dir = destination / "python"
    python_dir.mkdir(parents=True)
    for entry in lock["notices"]:
        (python_dir / entry["file"]).write_bytes(fetch_verified(entry["url"], entry["sha256"]))
    (python_dir / "SOURCES.json").write_text(json.dumps(lock, indent=2) + "\n", encoding="utf-8")


def write_license_inventory(packages: Path, destination: Path) -> None:
    importlib.invalidate_caches()
    records = []
    for dist in sorted(distributions(path=[str(packages)]), key=lambda item: item.metadata["Name"].lower()):
        name = dist.metadata["Name"]
        notices = {}
        for entry in dist.files or ():
            if ".dist-info" not in str(entry) or not (
                any(part.lower() == "licenses" for part in entry.parts)
                or entry.name.lower().startswith(("license", "copying", "notice", "authors"))
            ):
                continue
            source = dist.locate_file(entry)
            if source.is_file():
                notices[str(entry)] = hashlib.sha256(source.read_bytes()).hexdigest()
        if name.lower() == "streamlit":
            for file, checksum in STREAMLIT_NOTICES.items():
                notices[f"third-party/streamlit/{file}"] = checksum
        if not notices:
            raise RuntimeError(f"No bundled license notice found for {name} {dist.version}")
        records.append({
            "name": name, "version": dist.version,
            "license_expression": dist.metadata.get("License-Expression"),
            "license_metadata": dist.metadata.get("License"),
            "license_classifiers": [value for value in dist.metadata.get_all("Classifier", []) if value.startswith("License ::")],
            "notice_sha256": notices,
        })
    destination.write_text(json.dumps({
        "scope": "Installed runtime wheel notices; presence and hashes, not an automatic legal approval",
        "distributions": records,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def add_runtime_notices(packages: Path, destination: Path) -> None:
    # The target can have been populated since the previous metadata lookup.
    importlib.invalidate_caches()
    versions = {dist.metadata["Name"].lower(): dist.version for dist in distributions(path=[str(packages)])}
    for name, version in PACKAGE_VERSIONS.items():
        if versions.get(name) != version:
            raise RuntimeError(f"Re-audit bundled notices for {name}: expected {version}, got {versions.get(name)}")

    notices = {name: fetch_notice(name, expected) for name, expected in STREAMLIT_NOTICES.items()}
    streamlit_dir = destination / "streamlit"
    streamlit_dir.mkdir(parents=True)
    for name, data in notices.items():
        (streamlit_dir / name).write_bytes(data)
    (streamlit_dir / "SOURCE.txt").write_text(
        f"Streamlit {PACKAGE_VERSIONS['streamlit']} (commit {STREAMLIT_COMMIT})\n"
        f"https://github.com/streamlit/streamlit/tree/{STREAMLIT_COMMIT}\n",
        encoding="utf-8",
    )

    certifi_dir = destination / "certifi"
    certifi_dir.mkdir(parents=True)
    (certifi_dir / "SOURCE.txt").write_text(
        "Source for the bundled certifi release (Mozilla Public License 2.0):\n"
        f"{_CERTIFI_SOURCE}\nSHA-256: {_CERTIFI_SHA256}\n"
        "See the license included with the installed wheel under runtime/packages.\n",
        encoding="utf-8",
    )

    elk_dir = destination / "elkjs"
    elk_dir.mkdir(parents=True)
    (elk_dir / "SOURCE.txt").write_text(
        "Streamlit 1.67.0 frontend: elkjs 0.9.3 (EPL-2.0).\n"
        f"Version evidence: {_STREAMLIT_RAW}/frontend/yarn.lock\n"
        "Obtain the source and build instructions without charge:\n"
        "https://github.com/kieler/elkjs/tree/a8304cf79fde75bc2ab1a89d28320f53f8637436\n"
        "https://github.com/kieler/elkjs/archive/a8304cf79fde75bc2ab1a89d28320f53f8637436.tar.gz\n"
        "Upstream release notes identify ELK 0.9.1 plus the unreleased ELK #955 fix:\n"
        "https://github.com/kieler/elkjs/releases/tag/0.9.3\n"
        "https://github.com/eclipse-elk/elk/tree/62d5909f96fad541bc101ad52dabaece6b7eab7e\n"
        "https://github.com/eclipse-elk/elk/commit/7ca51784e42a24201f29bc13e458728b6fc61cdc\n"
        "Wrapper src/, Java sources, build scripts and the unminified worker are available there.\n"
        "Veilnexa does not modify elkjs/ELK. The full EPL-2.0 text is retained in\n"
        "third-party/streamlit/NOTICES (elkjs section); this source-access notice\n"
        "and that license must remain with redistributions of the component.\n",
        encoding="utf-8",
    )
