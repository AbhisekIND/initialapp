import httpx

from app.core.config import settings


class FinancialDataClient:
    def __init__(self) -> None:
        self.http = httpx.Client(timeout=30)

    def fetch_yahoo_summary(self, ticker: str) -> dict:
        url = f"{settings.yahoo_finance_base_url}/v10/finance/quoteSummary/{ticker}"
        params = {"modules": "summaryDetail,financialData"}
        response = self.http.get(url, params=params)
        response.raise_for_status()
        return response.json()

    def fetch_fmp_profile(self, ticker: str) -> dict:
        url = f"{settings.fmp_base_url}/profile/{ticker}"
        response = self.http.get(url, params={"apikey": settings.fmp_api_key})
        response.raise_for_status()
        data = response.json()
        return data[0] if data else {}

    def fetch_alpha_vantage_overview(self, ticker: str) -> dict:
        url = f"{settings.alpha_vantage_base_url}/query"
        params = {
            "function": "OVERVIEW",
            "symbol": ticker,
            "apikey": settings.alpha_vantage_api_key,
        }
        response = self.http.get(url, params=params)
        response.raise_for_status()
        return response.json()
