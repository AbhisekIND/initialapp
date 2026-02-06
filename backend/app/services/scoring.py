from dataclasses import dataclass
from statistics import mean


@dataclass(frozen=True)
class ScoreInput:
    revenue_cagr: float
    eps_cagr: float
    roic: float
    operating_margins: list[float]
    debt_to_equity: float
    free_cash_flow_years_positive: int
    interest_coverage: float
    pe_current: float
    pe_historical_avg: float
    peg: float
    price_to_fcf: float
    sector_price_to_fcf: float
    promoter_holding_trend_positive: bool
    governance_red_flags: bool


@dataclass(frozen=True)
class ScoreResult:
    total: float
    business_quality: float
    financial_strength: float
    valuation: float
    governance_risk: float
    recommendation: str


def _is_margin_stable(margins: list[float]) -> bool:
    if len(margins) < 3:
        return False
    avg_margin = mean(margins)
    variance = mean([(m - avg_margin) ** 2 for m in margins])
    return variance <= 4.0


def score_company(data: ScoreInput) -> ScoreResult:
    business_quality = 0.0
    if data.revenue_cagr > 0.10:
        business_quality += 10
    if data.eps_cagr > 0.10:
        business_quality += 10
    if data.roic > 0.15:
        business_quality += 10
    if _is_margin_stable(data.operating_margins):
        business_quality += 10

    financial_strength = 0.0
    if data.debt_to_equity < 0.5:
        financial_strength += 10
    if data.free_cash_flow_years_positive >= 4:
        financial_strength += 10
    if data.interest_coverage > 5:
        financial_strength += 5

    valuation = 0.0
    if data.pe_current < data.pe_historical_avg:
        valuation += 10
    if data.peg < 1.5:
        valuation += 10
    if data.price_to_fcf <= data.sector_price_to_fcf:
        valuation += 5

    governance_risk = 0.0
    if data.promoter_holding_trend_positive:
        governance_risk += 5
    if not data.governance_red_flags:
        governance_risk += 5

    total = business_quality + financial_strength + valuation + governance_risk

    if total >= 75:
        recommendation = "Buy"
    elif total >= 55:
        recommendation = "Hold"
    else:
        recommendation = "Sell/Avoid"

    return ScoreResult(
        total=total,
        business_quality=business_quality,
        financial_strength=financial_strength,
        valuation=valuation,
        governance_risk=governance_risk,
        recommendation=recommendation,
    )
