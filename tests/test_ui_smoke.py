from pathlib import Path
import pytest
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]

@pytest.fixture
def demo(monkeypatch, tmp_path):
    monkeypatch.setenv("EDUTRACK_DB", str(tmp_path / "ui.sqlite3"))
    return tmp_path

def test_home_add_course(demo):
    app = AppTest.from_file(str(ROOT / "app.py")).run()
    assert not app.exception
    app.text_input[0].set_value("CS101")
    app.text_input[1].set_value("Programming")
    app.button[0].click().run()
    assert not app.exception
    assert app.metric[0].value == "4.00"

@pytest.mark.parametrize("filename", [
    "01_Edit_Course.py", "02_Delete_Course.py", "03_Prerequisites.py",
    "04_Semester_Planning.py", "05_GPA_Prediction.py", "06_PDF_Report.py",
])
def test_feature_page_loads(demo, filename):
    app = AppTest.from_file(str(ROOT / "pages" / filename)).run()
    assert not app.exception
