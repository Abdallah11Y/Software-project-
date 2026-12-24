"""Exercise the feature forms against the same isolated demo workspace."""
from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest
from webcore import Store

ROOT = Path(__file__).resolve().parents[1]

@pytest.fixture
def demo(monkeypatch, tmp_path):
    path = tmp_path / "ui.sqlite3"
    monkeypatch.setenv("EDUTRACK_DB", str(path))
    store = Store(path)
    store.add("test-workspace", "CS101", "Programming", 3, "A")
    store.add("test-workspace", "MATH101", "Calculus", 3, "B")
    return store

def page(filename):
    app = AppTest.from_file(str(ROOT / "pages" / filename))
    app.session_state["workspace_id"] = "test-workspace"
    app.run()
    assert not app.exception
    return app

def test_edit_form(demo):
    app = page("01_Edit_Course.py")
    app.selectbox[0].select("MATH101").run()
    app.text_input[0].set_value("Calculus II")
    app.selectbox[1].select("A")
    app.button[0].click().run()
    assert not app.exception
    assert demo.gpa("test-workspace") == 4.0
    assert next(c for c in demo.courses("test-workspace") if c.course_code == "MATH101").name == "Calculus II"

def test_delete_requires_confirmation(demo):
    app = page("02_Delete_Course.py")
    assert app.button[0].disabled
    app.selectbox[0].select("MATH101").run()
    app.checkbox[0].check().run()
    assert not app.button[0].disabled
    app.button[0].click().run()
    assert not app.exception
    assert len(demo.courses("test-workspace")) == 1
    assert demo.gpa("test-workspace") == 4.0

def test_prerequisite_form(demo):
    app = page("03_Prerequisites.py")
    app.text_input[0].set_value("CS201")
    app.text_input[1].set_value("CS101")
    app.button[0].click().run()
    app.text_input[2].set_value("CS201").run()
    assert not app.exception
    assert any("Eligible" in message.value for message in app.success)

def test_semester_form(demo):
    app = page("04_Semester_Planning.py")
    app.text_input[0].set_value("Fall")
    app.button[0].click().run()
    app.selectbox[1].select("CS101")
    app.button[1].click().run()
    assert not app.exception
    assert app.metric[0].value == "4.00"

def test_prediction_form_is_read_only(demo):
    app = page("05_GPA_Prediction.py")
    app.selectbox[0].select("B").run()
    assert not app.exception
    assert app.metric[0].value == "3.50"
    assert app.metric[1].value == "3.33"
    assert len(demo.courses("test-workspace")) == 2

def test_pdf_page_with_records(demo):
    app = page("06_PDF_Report.py")
    assert not app.exception
    assert len(app.get("download_button")) == 1
