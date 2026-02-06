# Long-Term Equity Analyzer - Design Notes

## Backend Folder Structure
```
backend/
  app/
    ai/
      explainer.py
      prompt_template.py
    api/
      deps.py
      routes/
        analysis.py
        auth.py
        portfolio.py
    core/
      config.py
    db/
      schema.sql
      session.py
    models/
      base.py
      holding.py
      portfolio.py
      score_breakdown.py
      stock_snapshot.py
      user.py
    schemas/
      auth.py
      holding.py
      portfolio.py
      score.py
    services/
      auth.py
      data_sources.py
      scoring.py
    main.py
  requirements.txt
```

## Database Schema
See `backend/app/db/schema.sql` for the PostgreSQL schema.

## API Endpoints
- `POST /auth/register` → creates a user and returns an API token.
- `POST /portfolios/` → create a portfolio (requires `X-API-Token`).
- `POST /portfolios/{portfolio_id}/holdings` → add holding (requires `X-API-Token`).
- `GET /analysis/{ticker}` → returns score breakdown, explanation template, and risks.

## Scoring Engine
Implemented in `backend/app/services/scoring.py` with a deterministic 100-point model.

## Prompt Template (AI Explanation)
Stored in `backend/app/ai/prompt_template.py`. The LLM never assigns recommendations; it only explains results.

## Frontend Component Structure
```
frontend/
  src/
    App.tsx
    styles.css
    components/
      Dashboard.tsx
      Explanation.tsx
      RiskFlags.tsx
      ScoreBreakdown.tsx
      StockCard.tsx
    lib/
      api.ts
```

## Determinism
The score is computed using explicit rules; the AI only explains outcomes and risks.
