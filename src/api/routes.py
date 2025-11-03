# src/api/routes.py
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from typing import Any, Dict, List
from src.api.middleware import jwt_auth
from src.modules.doc_extraction import process_sec_dti, process_bir
from src.modules.matching import calculate_borrower_score, rank_lenders_for_borrower
from src.modules.llm_prompts import explain_match, generate_coaching, generate_term_sheet

router = APIRouter()

@router.post("/extract/sec-dti", dependencies=[Depends(jwt_auth)])
async def extract_sec_dti(file: UploadFile = File(...)) -> Dict[str, Any]:
    """Process SEC/DTI certificate and return structured JSON"""
    content = await file.read()
    # process_sec_dti accepts bytes (PDF/image)
    result = process_sec_dti(content)
    return result

@router.post("/extract/bir", dependencies=[Depends(jwt_auth)])
async def extract_bir(file: UploadFile = File(...)) -> Dict[str, Any]:
    content = await file.read()
    result = process_bir(content)
    return result

@router.post("/match/calculate", dependencies=[Depends(jwt_auth)])
def match_calculate(borrower: Dict = None, lenders: List[Dict] = None) -> Dict:
    """
    Borrower and lenders are JSON payloads. Example minimal borrower:
    {
      "financials": {"current_ratio":1.5, "de_ratio": 0.6, "ebitda_margin":0.12},
      "industry": "Manufacturing",
      "tenure_years": 5
    }
    lenders: list of lender criteria objects (see tests)
    """
    if borrower is None or lenders is None:
        raise HTTPException(status_code=400, detail="borrower and lenders required")
    ranked = rank_lenders_for_borrower(borrower, lenders)
    return {"ranked_matches": ranked}

@router.post("/llm/explain", dependencies=[Depends(jwt_auth)])
def llm_explain(match_info: Dict):
    """
    match_info: { "borrower": {...}, "lender": {...}, "scores": {...} }
    """
    text = explain_match(match_info)
    return {"justification": text}

@router.post("/llm/coaching", dependencies=[Depends(jwt_auth)])
def llm_coaching(borrower: Dict):
    coaching = generate_coaching(borrower)
    return coaching

@router.post("/llm/term-sheet", dependencies=[Depends(jwt_auth)])
def llm_term_sheet(borrower: Dict, lender: Dict):
    ts = generate_term_sheet(borrower, lender)
    return ts
