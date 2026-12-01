from streamlit.testing.v1 import AppTest
from pathlib import Path

APP = Path(__file__).resolve().parents[2] / "app.py"


def test_demo_starts_without_uploader_and_has_no_exceptions(monkeypatch):
    monkeypatch.delenv("DOCSHIELD_MODE",raising=False)
    app = AppTest.from_file(APP).run()
    assert not app.exception
    assert any("Demo" in element.proto.body for element in app.get("html"))
    assert not app.get("file_uploader")


def test_unknown_mode_stays_demo(monkeypatch):
    monkeypatch.setenv("DOCSHIELD_MODE","unexpected")
    app = AppTest.from_file(APP).run()
    assert not app.exception and not app.get("file_uploader")
