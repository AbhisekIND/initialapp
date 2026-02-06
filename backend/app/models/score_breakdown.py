from sqlalchemy import Float, ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class ScoreBreakdown(Base):
    __tablename__ = "score_breakdowns"

    id: Mapped[int] = mapped_column(primary_key=True)
    holding_id: Mapped[int] = mapped_column(ForeignKey("holdings.id"))
    score_date: Mapped[str] = mapped_column(String(20))
    total_score: Mapped[float] = mapped_column(Float)
    business_quality: Mapped[float] = mapped_column(Float)
    financial_strength: Mapped[float] = mapped_column(Float)
    valuation: Mapped[float] = mapped_column(Float)
    governance_risk: Mapped[float] = mapped_column(Float)
    recommendation: Mapped[str] = mapped_column(String(20))

    holding = relationship("Holding", back_populates="scores")
