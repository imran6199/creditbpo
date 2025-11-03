# tests/test_doc_extraction.py
from src.modules.doc_extraction import process_sec_dti, process_bir

def test_sec_dti_mock(tmp_path):
    content = b"%PDF-1.4 mock pdf content"
    out = process_sec_dti(content)
    assert "companyName" in out
    assert "businessNumber" in out

def test_bir_mock(tmp_path):
    content = b"mock bir content"
    out = process_bir(content)
    assert "taxId" in out or "registered_name" in out
