from PIL import Image
import pytest

from src.models import Box, Detection
from src.workflow import DocumentSession, parse_detections


def detection():
    return Detection("test", "manual", (Box(1, 1, 5, 5),), "manual", "not_applicable")


def test_approval_invalidated_by_every_revision():
    session = DocumentSession(Image.new("RGB", (20, 10)))
    session.replace([detection()])
    with pytest.raises(ValueError):
        session.approve_and_export(reviewed=False)
    session.approve_and_export(reviewed=True)
    assert session.downloadable
    session.replace([detection()])
    assert not session.downloadable and session.output is None


def test_stale_document_and_revision_and_duplicates():
    session = DocumentSession(Image.new("RGB", (20, 10)))
    event = dict(document_id=session.document_id, revision=0, event_id="e1", detections=[detection().to_dict()])
    assert session.apply_event(event)
    assert not session.apply_event(event)
    assert not session.apply_event({**event, "document_id": "old"})
    assert not session.apply_event({**event, "revision": True})
    assert DocumentSession(Image.new("RGB", (20, 10))).document_id != session.document_id


@pytest.mark.parametrize("change", [{"selected": "true"}, {"kind": "secret"}, {"boxes": []}, {"id": ""}, {"source": "network"}])
def test_frontend_payload_is_untrusted(change):
    with pytest.raises(ValueError):
        parse_detections([{**detection().to_dict(), **change}], 20, 10)


def test_duplicate_ids_and_outside_rejected():
    with pytest.raises(ValueError):
        parse_detections([detection().to_dict()] * 2, 20, 10)
    with pytest.raises(ValueError):
        parse_detections([detection().to_dict()], 2, 2)


def test_no_selected_boxes_cannot_export():
    session = DocumentSession(Image.new("RGB", (20, 10)))
    with pytest.raises(ValueError):
        session.approve_and_export(reviewed=True)


def test_json_integral_floats_are_normalized():
    payload = detection().to_dict()
    payload["boxes"] = [{key: float(value) for key, value in payload["boxes"][0].items()}]
    assert parse_detections([payload], 20, 10)[0] == detection()
