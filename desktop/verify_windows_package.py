"""Check a built Veilnexa.exe through its public Windows entry point, not source."""
from __future__ import annotations

import argparse
from hashlib import file_digest
from io import BytesIO
import json
import os
from pathlib import Path
import platform
from queue import Empty, Queue
import re
import subprocess
import sys
import threading
import time
from urllib.request import ProxyHandler, build_opener

from PIL import Image, ImageChops, ImageDraw
from playwright.sync_api import expect, sync_playwright


def consume_output(pipe, queue):
    for line in pipe:
        queue.put(line.rstrip())


def run_browser(address, fixture, browser_channel, input_format):
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(channel=browser_channel)
        context = browser.new_context(viewport={"width": 1440, "height": 900}, accept_downloads=True)
        page = context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        response = page.goto(address)
        assert response is not None and response.ok
        expect(page.locator('input[type="file"]')).to_have_count(1)
        with Image.open(fixture) as input_image:
            source = input_image.convert("RGB")
        source_bytes = BytesIO()
        source.save(source_bytes, input_format, **({"quality": 96} if input_format == "JPEG" else {}))
        with Image.open(BytesIO(source_bytes.getvalue())) as uploaded_image:
            source = uploaded_image.convert("RGB")
        page.locator('input[type="file"]').set_input_files({
            "name": f"test-fixture.{input_format.lower()}",
            "mimeType": f"image/{input_format.lower()}", "buffer": source_bytes.getvalue(),
        })
        page.get_by_role("button", name="Yüklenen görüntüyü aç", exact=True).click()
        expect(page.locator("svg.canvas")).to_be_visible()
        page.get_by_role("button", name="Analiz et", exact=True).click()
        expect(page.locator(".box")).to_have_count(4, timeout=60000)
        expect(page.get_by_role("button", name="Sansürlenmiş PNG oluştur", exact=True)).to_be_disabled()
        page.locator(".delete").click()
        expect(page.locator(".box")).to_have_count(3)
        page.locator(".add-numeric").click()
        expect(page.locator(".box")).to_have_count(4)
        expect(page.locator(".studio")).to_have_attribute("aria-busy", "false")
        boxes = page.locator(".box:not(.excluded)").evaluate_all(
            "els=>els.map(e=>({x:+e.getAttribute('x'),y:+e.getAttribute('y'),w:+e.getAttribute('width'),h:+e.getAttribute('height')}))"
        )
        page.get_by_text("Tüm belgeyi gözden geçirdim; otomatik tespit alan kaçırabilir.", exact=True).click()
        page.get_by_role("button", name="Sansürlenmiş PNG oluştur", exact=True).click()
        with page.expect_download() as pending:
            page.get_by_role("button", name="PNG indir", exact=True).click()
        downloaded = pending.value
        assert downloaded.suggested_filename == "veilnexa-redacted.png"
        with Image.open(downloaded.path()) as actual:
            assert actual.mode == "RGB" and actual.info == {} and actual.size == source.size
            assert actual.format == "PNG"
            expected = source.copy()
            draw = ImageDraw.Draw(expected)
            for b in boxes:
                draw.rectangle((b["x"], b["y"], b["x"] + b["w"] - 1, b["y"] + b["h"] - 1), fill="black")
            assert ImageChops.difference(actual, expected).getbbox() is None
        assert not errors
        context.close()
        browser.close()


def verify(package, fixture, browser_channel, input_format):
    assert os.name == "nt"
    package = package.resolve(strict=True)
    launch = package / "Veilnexa.exe"
    with launch.open("rb") as handle:
        launcher_sha256 = file_digest(handle, "sha256").hexdigest()
    with subprocess.Popen(
        [str(launch), "--no-browser"], cwd=package.parent,
        stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
        text=True, encoding="utf-8", errors="replace",
    ) as process:
        q = Queue()
        worker = threading.Thread(target=consume_output, args=(process.stdout, q), daemon=True)
        worker.start()
        try:
            deadline = time.monotonic() + 160
            ready = None
            while time.monotonic() < deadline:
                try:
                    line = q.get(timeout=0.5)
                except Empty:
                    if process.poll() is not None:
                        raise RuntimeError("Packaged launcher failed before readiness.")
                    continue
                print(line, flush=True)
                found = re.fullmatch(r"Veilnexa hazır: (http://127\.0\.0\.1:\d+)", line)
                if found:
                    ready = found.group(1)
                    break
            assert ready is not None, "Packaged launcher did not report a loopback address."
            run_browser(ready, fixture.resolve(strict=True), browser_channel, input_format)
            process.stdin.write("\n")
            process.stdin.flush()
            assert process.wait(timeout=20) == 0
            try:
                with build_opener(ProxyHandler({})).open(ready + "/_stcore/health", timeout=1):
                    raise AssertionError("Packaged server still reachable after exit.")
            except OSError:
                pass
            proof = {
                "status": "PASS",
                "platform": platform.platform(),
                "launcher_sha256": launcher_sha256,
                "source_commit": json.loads((package / "BUILD.json").read_text(encoding="utf-8"))["source_commit"],
                "checks": ["packaged EXE", "loopback", f"local upload of synthetic {input_format}", "real OCR four candidates",
                           "delete and add boxes", "review gate", "actual PNG download", "all pixels", "no source metadata",
                           "server stops after Enter"],
                "limitation": "Automation alone does not prove a clean OS or the default-browser handoff; record these separately."
            }
            return proof
        finally:
            if process.poll() is None:
                process.kill()
                process.wait(timeout=10)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--package", type=Path, required=True, help="Extracted Veilnexa-Windows-x64 directory.")
    parser.add_argument("--fixture", type=Path, required=True, help="Only data/sample/public/sample-01.png from this repository.")
    parser.add_argument("--browser-channel", choices=("msedge", "chrome"), default=None)
    parser.add_argument("--input-format", choices=("PNG", "JPEG"), default="PNG")
    args = parser.parse_args()
    # Keep Turkish packaged output and diagnostics readable when redirected by Windows CI.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
        sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    print(json.dumps(verify(args.package, args.fixture, args.browser_channel, args.input_format), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
