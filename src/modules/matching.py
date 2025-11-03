# src/modules/matching.py
"""
Deterministic matching logic.
Implements scoring formulas per the handoff doc: transparent, testable, deterministic.
"""

from typing import Dict, List, Any
import math

DEFAULT_WEIGHTS = {
    "financial_health": 0.5,
    "risk_match": 0.3,
    "credit_fit": 0.2
}

def _normalize(value, min_v, max_v):
    if value is None:
        return 0.0
    if max_v == min_v:
        return 0.0
    return max(0.0, min(1.0, (value - min_v) / (max_v - min_v)))

def score_financial_health(financials: Dict[str, Any]) -> float:
    # Example simplified composite: current_ratio (higher better), ebitda_margin higher better
    cr = financials.get("current_ratio", 1.0)
    eb = financials.get("ebitda_margin", 0.05)
    # normalize against plausible ranges
    cr_n = _normalize(cr, 0.5, 3.0)
    eb_n = _normalize(eb, 0.0, 0.3)
    # weighted average
    return 0.6 * cr_n + 0.4 * eb_n

def score_risk_match(borrower: Dict, lender: Dict) -> float:
    # measure risk alignment: if borrower's de_ratio <= lender.max_de (if present), then good
    de = borrower.get("financials", {}).get("de_ratio", 1.0)
    lender_max_de = lender.get("risk_preferences", {}).get("max_de_ratio", 2.0)
    # lower debt/equity better
    if de is None:
        return 0.0
    return 1.0 if de <= lender_max_de else max(0.0, 1 - ((de - lender_max_de) / max(1.0, lender_max_de)))

def score_credit_fit(borrower: Dict, lender: Dict) -> float:
    # Fit for industry & tenure: exact industry match -> bonus
    industry_b = borrower.get("industry", "").lower()
    lender_inds = [i.lower() for i in lender.get("target_industries", [])]
    industry_bonus = 1.0 if industry_b in lender_inds else 0.5
    tenure = borrower.get("tenure_years", 0)
    tenure_n = _normalize(tenure, 0, 10)  # longer tenure slightly better
    return 0.7 * industry_bonus + 0.3 * tenure_n

def calculate_borrower_score(borrower: Dict, lender: Dict, weights: Dict = None) -> float:
    if weights is None:
        weights = DEFAULT_WEIGHTS
    fh = score_financial_health(borrower.get("financials", {}))
    rm = score_risk_match(borrower, lender)
    cf = score_credit_fit(borrower, lender)
    final = fh * weights["financial_health"] + rm * weights["risk_match"] + cf * weights["credit_fit"]
    # convert to 0-100 scale
    return round(final * 100, 2)

def rank_lenders_for_borrower(borrower: Dict, lenders: List[Dict]) -> List[Dict]:
    results = []
    for lender in lenders:
        score = calculate_borrower_score(borrower, lender)
        results.append({
            "lender_id": lender.get("id"),
            "lender_name": lender.get("name"),
            "score": score,
            "key_features": {
                "industry_match": borrower.get("industry") in lender.get("target_industries", []),
                "max_de_ok": borrower.get("financials", {}).get("de_ratio", 999) <= lender.get("risk_preferences", {}).get("max_de_ratio", 999)
            }
        })
    # sort desc
    results.sort(key=lambda r: r["score"], reverse=True)
    # add match_quality percentage (same as score here)
    for r in results:
        r["match_quality_pct"] = r["score"]
    return results
