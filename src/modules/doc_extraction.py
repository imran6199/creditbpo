# src/modules/doc_extraction.py
"""
Document extraction module.
- Provides process_sec_dti and process_bir functions.

Behavior:
- If environment variable GEMINI_API_KEY (or other LLM keys) are not present,
  these functions return mocked extraction outputs so you can develop downstream logic.
- If you provide credentials, the code contains a recommended call pattern (commented)
  that you can enable to use real Gemini/OpenAI multimodal endpoints.
"""

import os
import json
from typing import Dict, Any

GEMINI_KEY = os.environ.get("GEMINI_API_KEY")  # optional

def _mock_extract_sec_dti(content: bytes) -> Dict[str, Any]:
    # This is deterministic mock data for development / unit tests
    return {
        "companyName": {"value": "MockCo Industries", "confidence": 0.98},
        "businessNumber": {"value": "SEC-123456", "confidence": 0.95},
        "validity": {"from": {"value": "2023-01-01"}, "until": {"value": "2026-01-01"}},
        "raw_text": "Mocked OCR text snippet..."
    }

def _mock_extract_bir(content: bytes) -> Dict[str, Any]:
    return {
        "taxId": {"value": "BIR-987654", "confidence": 0.96},
        "registered_name": {"value": "MockCo Industries", "confidence": 0.95},
        "valid_until": {"value": "2025-12-31"},
        "raw_text": "BIR mocked text..."
    }

def process_sec_dti(file_bytes: bytes) -> Dict[str, Any]:
    """
    Extract fields from SEC/DTI PDF or image bytes.
    If GEMINI_KEY present, you'd call the LLM OCR endpoint; otherwise returns mock.
    """
    if not GEMINI_KEY:
        return _mock_extract_sec_dti(file_bytes)

    # PSEUDOCODE: enable actual call logic for your provider here.
    # Example (not functional) pseudo-steps:
    # 1. Prepare prompt containing desired JSON schema
    # 2. Send multipart request: file bytes + prompt to Gemini/LLM endpoint
    # 3. Parse JSON returned and return it with confidence fields.
    # Keep the structure identical to the mock response above.
    #
    # Actual provider SDK call depends on your chosen LLM provider.
    return _mock_extract_sec_dti(file_bytes)

def process_bir(file_bytes: bytes) -> Dict[str, Any]:
    if not GEMINI_KEY:
        return _mock_extract_bir(file_bytes)
    return _mock_extract_bir(file_bytes)
