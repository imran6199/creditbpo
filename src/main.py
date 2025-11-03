# src/main.py
from fastapi import FastAPI
from src.api.routes import router as api_router

app = FastAPI(title="CreditBPO AI Services API", version="0.1.0")
app.include_router(api_router, prefix="/api/v1")

@app.get("/", tags=["root"])
def root():
    return {"service": "ai-services-api", "status": "ok"}
