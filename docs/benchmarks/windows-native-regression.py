"""One regression measurement on the original 20 holdout samples; never recall-v1."""
from pathlib import Path
import hashlib
import json
import platform
import runpy
import sys
from time import perf_counter

from src.high_recall import analyze_document
from src.image_io import load_image
from src.runtime import OcrError, runtime_info

repository, output = (Path(value) for value in sys.argv[1:3])
scoring = runpy.run_path(str(repository / 'scripts/evaluate.py'))
manifest = repository / 'data/sample/manifest.json'
samples = [sample for sample in json.loads(manifest.read_text(encoding='utf-8'))['samples'] if sample['split'] == 'holdout']
assert len(samples) == 20
runtime = runtime_info()
counts = dict(tp=0, fp=0, fn=0)
durations, errors = [], 0
hashes = {}
geometry = dict(expected_pixels=0, covered_pixels=0, redacted_pixels=0, excess_pixels=0)
for sample in samples:
    image_path = manifest.parent / sample['image_path']
    data = image_path.read_bytes()
    hashes[sample['sample_id']] = hashlib.sha256(data).hexdigest()
    image = load_image(data)
    start = perf_counter()
    try:
        found = analyze_document(image)
    except OcrError:
        found = []
        errors += 1
    durations.append(perf_counter() - start)
    by_kind, areas = scoring['score'](sample['expected'], found)
    for result in by_kind.values():
        for key in counts:
            counts[key] += result[key]
    for key in geometry:
        geometry[key] += areas[key]
report = dict(
    date='2026-12-02', purpose='New native OCR regression only; no tuning and no recall-v1 evaluation access',
    dataset='Original 20 known synthetic holdout documents; not a new blind test', documents=len(samples),
    python=platform.python_version(), platform=platform.platform(), tesseract=runtime['version'],
    languages=['tur', 'eng'], omp_thread_limit=1, ocr_errors=errors,
    overall=scoring['ratios'](counts), geometry=geometry,
    p50_seconds=scoring['percentile'](durations, .5), p95_seconds=scoring['percentile'](durations, .95),
    input_sha256=hashes, manifest_sha256=hashlib.sha256(manifest.read_bytes()).hexdigest(),
    limitation='Single developer-host run using extracted package runtime and native OCR. No clean-OS, memory-peak, Cloud latency or 108-document benchmark claim.'
)
output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(json.dumps({key: value for key, value in report.items() if key != 'input_sha256'}, ensure_ascii=False), flush=True)
