from sqlalchemy import ForeignKey, Float, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.base import Base


class StockSnapshot(Base):
    __tablename__ = "stock_snapshots"

    id: Mapped[int] = mapped_column(primary_key=True)
    holding_id: Mapped[int] = mapped_column(ForeignKey("holdings.id"))
    fiscal_year: Mapped[int] = mapped_column(Integer)
    revenue: Mapped[float] = mapped_column(Float)
    eps: Mapped[float] = mapped_column(Float)
    roe: Mapped[float] = mapped_column(Float)
    roic: Mapped[float] = mapped_column(Float)
    free_cash_flow: Mapped[float] = mapped_column(Float)
    debt_to_equity: Mapped[float] = mapped_column(Float)
    interest_coverage: Mapped[float] = mapped_column(Float)
    operating_margin: Mapped[float] = mapped_column(Float)
    promoter_holding: Mapped[float] = mapped_column(Float)
    dividend_paid: Mapped[float] = mapped_column(Float)
    pe_ratio: Mapped[float] = mapped_column(Float)
    peg_ratio: Mapped[float] = mapped_column(Float)
    price_to_fcf: Mapped[float] = mapped_column(Float)

    holding = relationship("Holding", back_populates="snapshots")
