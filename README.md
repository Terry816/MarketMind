# MarketMind AI

MarketMind AI is a full-stack AI-powered financial analytics platform for educational investment research. Users can register, search and import stocks, manage watchlists, track mock portfolio holdings, visualize portfolio allocation, refresh market data in the background, and generate AI-assisted stock and portfolio research summaries.

Market data and AI outputs are for educational demonstration only. This project does not provide financial advice, investment recommendations, trading instructions, or production-grade market data.

## Tech Stack

Frontend:
- React, TypeScript, Vite
- React Router, Axios, TanStack Query, Zustand
- Recharts for portfolio and price visualizations
- Vitest, React Testing Library, Playwright

Backend:
- Python, FastAPI, Uvicorn, Pydantic
- SQLAlchemy, Alembic, PostgreSQL
- JWT authentication with `python-jose`
- bcrypt password hashing with `passlib`
- Pandas and yfinance market-data ingestion
- Redis caching
- Celery background jobs
- OpenAI-compatible AI service with local fallback summaries
- Pytest

Infrastructure:
- Docker Compose with frontend, backend, PostgreSQL, Redis, and Celery worker
- GitHub Actions CI
- Health checks and structured backend logging
- AWS EC2 deployment path with Docker Compose

## Features

Implemented:
- JWT registration, login, logout, and protected routes
- Stock search and stock detail pages
- Provider-backed stock profile and historical price import through yfinance
- Historical close-price charting from PostgreSQL time-series data
- User-specific watchlist CRUD
- Mock portfolio holdings CRUD
- Portfolio analytics: invested capital, current value, unrealized gain/loss, allocation, top winner, and top loser
- Redis cache helpers for stock profiles, prices, portfolio analytics, and future expensive reads
- Celery async stock refresh jobs with `/jobs/{job_id}` polling
- AI stock and portfolio summaries persisted to `ai_summaries`
- Dockerized local/prod-style services
- Backend, frontend, and Playwright smoke tests

## Architecture

```text
React + TypeScript Frontend
        |
        | Axios + JWT
        v
FastAPI Backend
        |
        +---- PostgreSQL
        |       users, stocks, stock_prices, watchlists,
        |       portfolio_holdings, ai_summaries
        |
        +---- Redis
        |       cached stock profiles, price responses,
        |       Celery broker/result backend
        |
        +---- Celery Worker
        |       stock refresh jobs
        |
        +---- Market Data Provider
        |       yfinance today, provider abstraction for future APIs
        |
        +---- LLM Provider
                OpenAI API when configured, local fallback otherwise
```

## Repository Structure

```text
.
  backend/
    app/
      api/routes/
      core/
      db/
      models/
      schemas/
      services/
      tasks/
    alembic/
    scripts/
    tests/
    Dockerfile
  frontend/
    src/
      components/
      hooks/
      pages/
      routes/
      services/
      stores/
      types/
    e2e/
    Dockerfile
    nginx.conf
  docs/
  .github/workflows/ci.yml
  docker-compose.yml
```

## Database Schema

Core tables:
- `users`: authenticated accounts with hashed passwords
- `stocks`: company profiles, market metadata, current-ish quote data, provider sync timestamps
- `stock_prices`: daily OHLCV time-series data with a unique `stock_id + date` constraint
- `watchlist_items`: user-specific saved stocks
- `portfolio_holdings`: user-specific mock holdings
- `ai_summaries`: persisted AI summaries with model, prompt version, and input snapshot

## API Design

Health:
- `GET /health`

Auth:
- `POST /auth/register`
- `POST /auth/login`
- `GET /auth/me`

Stocks and ingestion:
- `GET /stocks/search?query=apple`
- `GET /stocks/popular`
- `GET /stocks/{ticker}`
- `GET /stocks/{ticker}/prices?range=1y`
- `POST /stocks/{ticker}/sync`
- `POST /stocks/{ticker}/sync-async`

Jobs:
- `GET /jobs/{job_id}`

Watchlist:
- `GET /watchlist`
- `POST /watchlist/{ticker}`
- `DELETE /watchlist/{ticker}`

Portfolio:
- `GET /portfolio/holdings`
- `POST /portfolio/holdings`
- `PUT /portfolio/holdings/{holding_id}`
- `DELETE /portfolio/holdings/{holding_id}`
- `GET /portfolio/analytics`

AI:
- `POST /ai/stocks/{ticker}/summary`
- `GET /ai/stocks/{ticker}/summary`
- `POST /ai/portfolio/summary`
- `GET /ai/portfolio/summary`

## Market Data Ingestion

The backend uses a provider abstraction in `backend/app/services/market_data/`:
- `MarketDataProvider` defines company profile, historical prices, and quote methods.
- `YFinanceProvider` fetches realistic educational/demo data with yfinance and Pandas.
- `MockProvider` supports offline development and deterministic tests.

`stock_ingestion_service.py` performs idempotent upserts:
- `sync_stock_profile`
- `sync_stock_prices`
- `sync_stock_full`
- `bulk_sync_stocks`

Historical daily price rows are stored in PostgreSQL, not called directly from the browser.

## Caching and Background Jobs

Redis support lives in `backend/app/core/cache.py` and is intentionally fail-soft for local development. Cache keys follow predictable names:
- `stock:profile:AAPL`
- `stock:prices:AAPL:1y`
- `portfolio:analytics:user:1`
- `watchlist:user:1`

Celery uses Redis as broker and result backend. The async refresh flow is:

1. Frontend calls `POST /stocks/AAPL/sync-async`.
2. FastAPI queues `stock.sync`.
3. Celery refreshes the profile and price rows.
4. Redis stock cache keys are invalidated.
5. Frontend polls `GET /jobs/{job_id}` and refetches stock data when complete.

## AI Research Summaries

AI routes generate educational summaries from structured stock and portfolio data. The service stores:
- summary type
- prompt version
- model name
- content
- input snapshot for auditability

If `OPENAI_API_KEY` is not configured, the backend returns a local template summary so the app remains demoable without paid API access.

## Local Development

Start infrastructure:

```bash
docker compose up -d postgres redis
```

Backend:

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
python scripts/seed_stocks.py
uvicorn app.main:app --reload
```

Celery worker:

```bash
cd backend
source .venv/bin/activate
celery -A app.tasks.celery_app.celery_app worker --loglevel=info
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

URLs:
- Frontend: `http://localhost:5173`
- API: `http://localhost:8000`
- Swagger: `http://localhost:8000/docs`
- Health: `http://localhost:8000/health`

## Docker Compose

Run the full containerized stack:

```bash
docker compose up -d --build
```

Services:
- `frontend`: nginx-served React build on `localhost:5173`
- `backend`: FastAPI on `localhost:8000`
- `worker`: Celery stock refresh worker
- `postgres`: PostgreSQL on host port `5433`
- `redis`: Redis on host port `6379`

For OpenAI-backed summaries, pass `OPENAI_API_KEY` in the shell before starting Compose:

```bash
OPENAI_API_KEY=sk-... docker compose up -d --build
```

## Environment Variables

Backend examples are in `backend/.env.example`:
- `DATABASE_URL`
- `JWT_SECRET_KEY`
- `CORS_ORIGINS`
- `REDIS_URL`
- `MARKET_DATA_PROVIDER`
- `OPENAI_API_KEY`
- `OPENAI_MODEL`

Frontend examples are in `frontend/.env.example`:
- `VITE_API_BASE_URL`

## Testing

Backend:

```bash
cd backend
pytest
```

Frontend:

```bash
cd frontend
npm test
npm run build
npm run test:e2e
```

Verified locally:
- Backend: `26 passed`
- Frontend unit test: `1 passed`
- Playwright smoke test: `1 passed`
- Production frontend build completes successfully

## CI/CD

GitHub Actions runs:
- backend dependency install
- Alembic migrations
- Pytest
- frontend dependency install
- Vitest
- frontend build
- Docker image builds for backend and frontend

Workflow file: `.github/workflows/ci.yml`

## AWS EC2 Deployment Path

Practical deployment target:

1. Launch an Ubuntu EC2 instance.
2. Install Docker, Docker Compose, and Git.
3. Clone the repository.
4. Configure production environment values.
5. Run `docker compose up -d --build`.
6. Open security group ports `22`, `80`, and `443`; keep direct backend/database ports private in a real deployment.
7. Put nginx or an AWS load balancer in front of the frontend/backend for a polished public deployment.
8. Add TLS with Certbot or an AWS-managed certificate.

## Demo Flow

Recommended demo:

1. Register and log in.
2. Search `AAPL`.
3. Import or refresh market data.
4. View stock profile and historical chart.
5. Add the stock to the watchlist.
6. Add a mock portfolio holding.
7. Show portfolio analytics and allocation chart.
8. Generate a stock AI summary.
9. Generate a portfolio AI summary after adding holdings.

## Resume Bullets

- Built a full-stack AI-powered financial analytics platform using React, TypeScript, FastAPI, PostgreSQL, Redis, Celery, and Docker, enabling users to search stocks, manage watchlists, track mock portfolios, and visualize performance.
- Developed a Python market-data ingestion pipeline with a provider-agnostic architecture to normalize company profiles and historical stock prices, persisting time-series data in PostgreSQL and reducing redundant reads through Redis caching.
- Integrated asynchronous background jobs with Celery and Redis for stock data refresh workflows, implemented JWT-protected REST APIs, and added CI checks through GitHub Actions.
- Added LLM-powered educational research summaries for stocks and portfolios, generating natural-language explanations of price trends, risk factors, diversification, and concentration from structured financial data.

## Future Improvements

- Add SEC Company Facts integration for official fundamentals.
- Add sector-level portfolio exposure analytics.
- Add scheduled nightly refresh jobs.
- Add full nginx reverse proxy and HTTPS production profile.
- Expand Playwright coverage to the full register, import, watchlist, portfolio, and AI flow.

## Disclaimer

MarketMind AI is a portfolio and education project. It should not be used for live trading, investment decisions, or production financial analysis.
