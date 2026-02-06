from pydantic import BaseModel


class ScoreBreakdown(BaseModel):
    total_score: float
    business_quality: float
    financial_strength: float
    valuation: float
    governance_risk: float
    recommendation: str


class ScoreResponse(BaseModel):
    ticker: str
    score: ScoreBreakdown
    explanation: str
    risks: list[str]
