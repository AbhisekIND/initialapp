from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, get_db
from app.models.holding import Holding
from app.models.portfolio import Portfolio
from app.schemas.holding import HoldingCreate, HoldingOut
from app.schemas.portfolio import PortfolioCreate, PortfolioOut

router = APIRouter(prefix="/portfolios", tags=["portfolios"])


@router.post("/", response_model=PortfolioOut)
def create_portfolio(
    payload: PortfolioCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
) -> PortfolioOut:
    portfolio = Portfolio(name=payload.name, user_id=user.id)
    db.add(portfolio)
    db.commit()
    db.refresh(portfolio)
    return portfolio


@router.post("/{portfolio_id}/holdings", response_model=HoldingOut)
def add_holding(
    portfolio_id: int,
    payload: HoldingCreate,
    db: Session = Depends(get_db),
    user=Depends(get_current_user),
) -> HoldingOut:
    portfolio = db.query(Portfolio).filter(Portfolio.id == portfolio_id, Portfolio.user_id == user.id).first()
    if not portfolio:
        raise HTTPException(status_code=404, detail="Portfolio not found")
    holding = Holding(
        portfolio_id=portfolio.id,
        ticker=payload.ticker,
        company_name=payload.company_name,
        sector=payload.sector,
    )
    db.add(holding)
    db.commit()
    db.refresh(holding)
    return holding
