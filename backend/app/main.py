from fastapi import FastAPI

from app.api.routes import analysis, auth, portfolio

app = FastAPI(title="Long-Term Equity Analyzer")

app.include_router(auth.router)
app.include_router(portfolio.router)
app.include_router(analysis.router)


@app.get("/")
def read_root() -> dict:
    return {"status": "ok"}
