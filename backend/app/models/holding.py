from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class Holding(Base):
    __tablename__ = "holdings"

    id: Mapped[int] = mapped_column(primary_key=True)
    portfolio_id: Mapped[int] = mapped_column(ForeignKey("portfolios.id"))
    ticker: Mapped[str] = mapped_column(String(20), index=True)
    company_name: Mapped[str] = mapped_column(String(255))
    sector: Mapped[str] = mapped_column(String(120))

    portfolio = relationship("Portfolio", back_populates="holdings")
    snapshots = relationship("StockSnapshot", back_populates="holding", cascade="all, delete")
    scores = relationship("ScoreBreakdown", back_populates="holding", cascade="all, delete")
