from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from scripts.benchmark_recall import verify_data
from src.models import Box


def test_locked_independent_families_and_geometry():
    samples=verify_data()
    assert Counter(s["split"] for s in samples)=={"development":36,"evaluation":108}
    for split in ("development","evaluation"):
        groups=Counter(s["group"] for s in samples if s["split"]==split)
        assert len(groups)==9 and len(set(groups.values()))==1
    for sample in samples:
        for truth in sample["expected"]:
            for box in truth["boxes"]:
                Box(**box).validate(sample["width"],sample["height"])
        if sample["group"]=="negative": assert not sample["expected"]


def test_frozen_benchmark_is_bound_to_current_algorithm_and_dependencies():
    root=Path(__file__).resolve().parents[2]
    freeze=json.loads((root/'data/recall-v1/candidate-freeze.json').read_text())
    for relative,digest in freeze['source_hashes'].items():
        assert sha256((root/relative).read_bytes().replace(b'\r\n',b'\n')).hexdigest()==digest,relative
