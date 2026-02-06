CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    api_token VARCHAR(64) UNIQUE NOT NULL
);

CREATE TABLE portfolios (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id),
    name VARCHAR(120) NOT NULL
);

CREATE TABLE holdings (
    id SERIAL PRIMARY KEY,
    portfolio_id INTEGER NOT NULL REFERENCES portfolios(id),
    ticker VARCHAR(20) NOT NULL,
    company_name VARCHAR(255) NOT NULL,
    sector VARCHAR(120) NOT NULL
);

CREATE TABLE stock_snapshots (
    id SERIAL PRIMARY KEY,
    holding_id INTEGER NOT NULL REFERENCES holdings(id),
    fiscal_year INTEGER NOT NULL,
    revenue DOUBLE PRECISION NOT NULL,
    eps DOUBLE PRECISION NOT NULL,
    roe DOUBLE PRECISION NOT NULL,
    roic DOUBLE PRECISION NOT NULL,
    free_cash_flow DOUBLE PRECISION NOT NULL,
    debt_to_equity DOUBLE PRECISION NOT NULL,
    interest_coverage DOUBLE PRECISION NOT NULL,
    operating_margin DOUBLE PRECISION NOT NULL,
    promoter_holding DOUBLE PRECISION NOT NULL,
    dividend_paid DOUBLE PRECISION NOT NULL,
    pe_ratio DOUBLE PRECISION NOT NULL,
    peg_ratio DOUBLE PRECISION NOT NULL,
    price_to_fcf DOUBLE PRECISION NOT NULL
);

CREATE TABLE score_breakdowns (
    id SERIAL PRIMARY KEY,
    holding_id INTEGER NOT NULL REFERENCES holdings(id),
    score_date VARCHAR(20) NOT NULL,
    total_score DOUBLE PRECISION NOT NULL,
    business_quality DOUBLE PRECISION NOT NULL,
    financial_strength DOUBLE PRECISION NOT NULL,
    valuation DOUBLE PRECISION NOT NULL,
    governance_risk DOUBLE PRECISION NOT NULL,
    recommendation VARCHAR(20) NOT NULL
);
