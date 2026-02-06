from app.services.scoring import ScoreInput, ScoreResult


def build_prompt(data: ScoreInput, score: ScoreResult, sector_context: str) -> str:
    return f"""
You are an analyst assistant. You do NOT make buy/hold/sell decisions.
Your job is to explain the score from a deterministic rules engine.

Company fundamentals summary:
- Revenue CAGR (5Y): {data.revenue_cagr:.2%}
- EPS CAGR (5Y): {data.eps_cagr:.2%}
- ROIC: {data.roic:.2%}
- Operating margins (5Y): {data.operating_margins}
- Debt/Equity: {data.debt_to_equity:.2f}
- Positive FCF years (5Y): {data.free_cash_flow_years_positive}
- Interest coverage: {data.interest_coverage:.2f}
- Current PE: {data.pe_current:.2f}
- Historical avg PE: {data.pe_historical_avg:.2f}
- PEG: {data.peg:.2f}
- Price/FCF: {data.price_to_fcf:.2f}
- Sector Price/FCF: {data.sector_price_to_fcf:.2f}
- Promoter holding stable/increasing: {data.promoter_holding_trend_positive}
- Governance red flags: {data.governance_red_flags}

Score breakdown:
- Business Quality: {score.business_quality}/40
- Financial Strength: {score.financial_strength}/25
- Valuation: {score.valuation}/25
- Governance & Risk: {score.governance_risk}/10
- Total Score: {score.total}/100
- Recommendation (rules engine): {score.recommendation}

Sector context:
{sector_context}

Write a clear explanation of why each sub-score was earned, highlight strengths,
weaknesses, and long-term risks. Do NOT add predictions or price targets.
Return a short disclaimer that this is educational analysis.
""".strip()
