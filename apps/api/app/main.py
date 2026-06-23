from datetime import datetime, timezone
from hashlib import sha256
from typing import Literal

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from .config import get_settings


settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="0.1.0",
    description="API skeleton for BullBazaar Alpha market intelligence.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ScoreCard(BaseModel):
    symbol: str
    company: str
    score: int
    tier: Literal["strong", "moderate", "neutral", "weak", "bearish"]
    confidence: float
    reasons: list[str]


class AuditRecord(BaseModel):
    market: str
    export_date: str
    prediction_count: int
    model_version: str
    generated_at: str
    sha256_digest: str


@app.get("/")
def root() -> dict[str, str]:
    return {
        "service": settings.app_name,
        "environment": settings.environment,
        "status": "ok",
    }


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "healthy"}


@app.get("/v1/scores", response_model=list[ScoreCard])
def sample_scores() -> list[ScoreCard]:
    return [
        ScoreCard(
            symbol="RELIANCE",
            company="Reliance Industries",
            score=86,
            tier="strong",
            confidence=0.73,
            reasons=["Delivery accumulation", "Positive filing sentiment", "Sector strength"],
        ),
        ScoreCard(
            symbol="HDFCBANK",
            company="HDFC Bank",
            score=68,
            tier="moderate",
            confidence=0.61,
            reasons=["Rate-sensitive regime", "Improving breadth", "Neutral options skew"],
        ),
        ScoreCard(
            symbol="INFY",
            company="Infosys",
            score=47,
            tier="neutral",
            confidence=0.54,
            reasons=["Upcoming results", "Mixed IT sector momentum", "Volatility elevated"],
        ),
    ]


@app.get("/v1/audit/latest", response_model=AuditRecord)
def latest_audit_record() -> AuditRecord:
    generated_at = datetime.now(timezone.utc).isoformat()
    payload = "bullbazaar-alpha-demo|india-score-v0|1538"
    return AuditRecord(
        market="NSE/BSE",
        export_date=generated_at[:10],
        prediction_count=1538,
        model_version="india-score-v0",
        generated_at=generated_at,
        sha256_digest=sha256(payload.encode("utf-8")).hexdigest(),
    )
