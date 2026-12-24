from io import BytesIO
from pypdf import PdfReader
from features.reports import generate_pdf,report_for_workspace
from models import Course

def test_pdf():
    data=generate_pdf([Course('CS101','Programming & Logic',3,'A')],{'CS101':'Fall'})
    assert data.startswith(b'%PDF')
    text=' '.join(p.extract_text() for p in PdfReader(BytesIO(data)).pages)
    assert all(x in text for x in ['CS101','Programming & Logic','4.00','Fall'])

def test_empty_and_isolation(store):
    store.add('b','PRIVATE','Other',3,'A')
    text=PdfReader(BytesIO(report_for_workspace(store,'a'))).pages[0].extract_text()
    assert 'No courses recorded' in text and '0.00' in text and 'PRIVATE' not in text
