# src/modules/llm_prompts.py
"""
LLM helper functions.

- If LLM API key (GEMINI/OPENAI) present, you can implement actual calls.
- For dev/test we return structured mock outputs that match spec.
"""

import os
from typing import Dict, Any

LLM_PROVIDER = os.environ.get("LLM_PROVIDER", "")  # e.g., "gemini" or "openai"
LLM_KEY = os.environ.get("LLM_API_KEY")

def _mock_explain(match_info: Dict) -> str:
    borrower = match_info.get("borrower", {})
    lender = match_info.get("lender", {})
    score = match_info.get("scores", {}).get("final_score", match_info.get("score"))
    industry = borrower.get("industry", "the borrower's industry")
    lender_name = lender.get("name", "This lender")
    return f"{lender_name} is a good match because your {industry} business aligns with their target industries and your financial profile indicates reasonable stability (score {score})."

def explain_match(match_info: Dict) -> str:
    # If you have LLM_KEY, call the provider. Otherwise return mock.
    if not LLM_KEY:
        return _mock_explain(match_info)
    # PSEUDOCODE: call provider (Gemini/OpenAI) with prompt containing borrower/lender features,
    # request a one-sentence justification. Ensure deterministic prompt templates.
    return _mock_explain(match_info)

def _mock_coaching(borrower: Dict) -> Dict:
    snapshot = f"Your main metrics: current_ratio={borrower.get('financials', {}).get('current_ratio','N/A')}, de_ratio={borrower.get('financials', {}).get('de_ratio','N/A')}."
    insights = [
        "Consider reducing short-term liabilities to improve current ratio.",
        "Obtain missing certifications to increase lender confidence."
    ]
    checklist = [
        "Upload latest audited financial statements.",
        "Provide recent bank statements (3 months).",
        "Get business registration documents verified."
    ]
    return {"snapshot": snapshot, "insights": insights, "checklist": checklist}

def generate_coaching(borrower: Dict) -> Dict:
    if not LLM_KEY:
        return _mock_coaching(borrower)
    return _mock_coaching(borrower)

def _mock_term_sheet(borrower: Dict, lender: Dict) -> Dict:
    # simplistic term selection - rule based
    base_rate = lender.get("base_rate", 12.0)
    tenor = 24 if borrower.get("financials", {}).get("ebitda_margin", 0.05) >= 0.1 else 12
    note = f"Suggested starting point: {base_rate}% over {tenor} months based on lender products and your financial profile."
    return {"rate": base_rate, "tenor_months": tenor, "note": note}

def generate_term_sheet(borrower: Dict, lender: Dict) -> Dict:
    if not LLM_KEY:
        return _mock_term_sheet(borrower, lender)
    return _mock_term_sheet(borrower, lender)
