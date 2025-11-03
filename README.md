# CreditBPO AI Services API (ai-services-api)

## Overview
This microservice encapsulates all AI-related endpoints for the CreditBPO Matching Platform:
- Document extraction (SEC/DTI, BIR)
- Deterministic matching (rule-based scoring)
- LLM-driven explainability, coaching, and term-sheet generation

It intentionally separates deterministic scoring (the critical path) from LLMs (explainability + coaching).

## Quick start (local dev)
1. Create a virtual env and install:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
