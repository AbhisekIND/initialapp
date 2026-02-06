from pydantic import BaseModel


class HoldingCreate(BaseModel):
    ticker: str
    company_name: str
    sector: str


class HoldingOut(BaseModel):
    id: int
    ticker: str
    company_name: str
    sector: str

    class Config:
        from_attributes = True
