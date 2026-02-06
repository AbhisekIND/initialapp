from fastapi import APIRouter

from app.ai.explainer import build_explanation
from app.schemas.score import ScoreBreakdown, ScoreResponse
from app.services.scoring import ScoreInput, score_company

router = APIRouter(prefix="/analysis", tags=["analysis"])


@router.get("/{ticker}", response_model=ScoreResponse)
def analyze_ticker(ticker: str) -> ScoreResponse:
    # Placeholder deterministic input to demonstrate scoring engine
    sample_input = ScoreInput(
        revenue_cagr=0.12,
        eps_cagr=0.14,
        roic=0.18,
        operating_margins=[18.2, 19.1, 18.7, 19.5, 18.9],
        debt_to_equity=0.32,
        free_cash_flow_years_positive=5,
        interest_coverage=7.2,
        pe_current=22.0,
        pe_historical_avg=26.5,
        peg=1.2,
        price_to_fcf=18.0,
        sector_price_to_fcf=20.0,
        promoter_holding_trend_positive=True,
        governance_red_flags=False,
    )

    score = score_company(sample_input)
    explanation = build_explanation(sample_input, score, sector_context="Sector average ROIC: 14%.")
    risks = [
        "Revenue concentration in top clients",
        "Input cost inflation risk",
        "Regulatory changes for capital allocation",
    ]

    return ScoreResponse(
        ticker=ticker.upper(),
        score=ScoreBreakdown(
            total_score=score.total,
            business_quality=score.business_quality,
            financial_strength=score.financial_strength,
            valuation=score.valuation,
            governance_risk=score.governance_risk,
            recommendation=score.recommendation,
        ),
        explanation=explanation,
        risks=risks,
    )
