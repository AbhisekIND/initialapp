# Long-Term Equity Analyzer (India)

AI-assisted, rules-based equity portfolio analysis focused on 3-10 year horizons. The rules engine determines Buy/Hold/Sell; the AI only explains the results.

## Quick Start
### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Core Principles
- Deterministic 100-point scoring system.
- AI used only for explanation, risks, and sector comparison.
- No price targets, no return forecasts, no short-term trading signals.

## Documentation
- Architecture and deliverables: `docs/app-design.md`
- Example output: `docs/example-output.md`

## Disclaimers
Educational analysis only; not financial advice.
