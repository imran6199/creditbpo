# tests/test_matching.py
from src.modules.matching import calculate_borrower_score, rank_lenders_for_borrower

def test_calculate_score_basic():
    borrower = {
        "financials": {"current_ratio": 1.8, "ebitda_margin": 0.15, "de_ratio": 0.5},
        "industry": "Manufacturing",
        "tenure_years": 4
    }
    lender = {
        "id": "L1",
        "name": "Manufacture Bank",
        "target_industries": ["Manufacturing", "Textile"],
        "risk_preferences": {"max_de_ratio": 1.0},
        "base_rate": 10.5
    }
    score = calculate_borrower_score(borrower, lender)
    assert isinstance(score, float)
    assert score >= 0 and score <= 100

def test_rank_lenders():
    borrower = {
        "financials": {"current_ratio": 1.0, "ebitda_margin": 0.07, "de_ratio": 1.2},
        "industry": "Food",
        "tenure_years": 2
    }
    lenders = [
        {"id":"L1", "name":"Bank A", "target_industries":["Food"], "risk_preferences":{"max_de_ratio":1.5}},
        {"id":"L2", "name":"Bank B", "target_industries":["Manufacturing"], "risk_preferences":{"max_de_ratio":0.8}}
    ]
    ranked = rank_lenders_for_borrower(borrower, lenders)
    assert ranked[0]["lender_id"] == "L1"
