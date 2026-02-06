from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "LongTerm Equity Analyzer"
    database_url: str = "postgresql+psycopg2://user:password@localhost:5432/lt_equity"
    fmp_api_key: str = ""
    alpha_vantage_api_key: str = ""
    yahoo_finance_base_url: str = "https://query1.finance.yahoo.com"
    fmp_base_url: str = "https://financialmodelingprep.com/api/v3"
    alpha_vantage_base_url: str = "https://www.alphavantage.co"


settings = Settings()
