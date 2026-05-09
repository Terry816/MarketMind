# MarketMind AI

MarketMind AI is a full-stack financial analytics and AI research platform. The long-term product lets users search stocks, save watchlists, track a mock portfolio, analyze portfolio allocation and risk exposure, ingest market data, cache expensive API results, and generate AI-assisted stock and portfolio summaries.

This repository currently implements **Phase 2: Core Product Implementation**. Users can register, log in with JWT authentication, search seeded stock data, manage a personalized watchlist, create mock portfolio holdings, edit/delete holdings, and view portfolio analytics in a responsive dashboard.

## Tech Stack

Frontend:
- React
- TypeScript
- Vite
- React Router
- Axios
- TanStack Query
- Zustand
- Recharts
- React Testing Library
- Playwright

Backend:
- Python
- FastAPI
- Uvicorn
- Pydantic
- SQLAlchemy
- Alembic
- PostgreSQL driver through `psycopg2-binary`
- JWT auth through `python-jose`
- bcrypt password hashing through `passlib`
- Pytest

Infrastructure:
- PostgreSQL
- Docker Compose
- GitHub Actions CI
- Environment-based configuration
- Structured JSON logging
- Health checks

Implemented in Phase 2:
- JWT authentication
- Protected API and frontend routes
- Stock search and stock detail pages
- User-specific watchlists
- Mock portfolio holdings CRUD
- Portfolio analytics and allocation charting
- Dashboard summary views

Planned later phases:
- Historical price ingestion and charts
- Pandas market-data ingestion
- Redis caching
- Background jobs with Celery or RQ
- AI-generated stock and portfolio summaries
- Dockerized AWS EC2 or ECS deployment

## Architecture

Local architecture:

```text
Browser
  |
  v
React + TypeScript Frontend
  |
  | HTTP requests
  v
FastAPI Backend
  |
  | SQLAlchemy ORM
  v
PostgreSQL Database
```

With Docker Compose:

```text
Browser
  |
  v
Frontend dev server
  |
  v
FastAPI backend
  |
  v
PostgreSQL container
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
    alembic/
    tests/
  frontend/
    src/
      components/
      hooks/
      pages/
      routes/
      services/
      types/
    e2e/
  docker-compose.yml
  README.md
```

## Health Check

Health check:

```text
GET /health
```

Successful response:

```json
{
  "status": "ok",
  "service": "marketmind-api",
  "version": "0.1.0",
  "database": "connected"
}
```

## Phase 2 API Surface

Authentication:
- `POST /auth/register`
- `POST /auth/login`
- `GET /auth/me`
- `GET /users/me`

Stocks:
- `GET /stocks/search?query=apple`
- `GET /stocks/{ticker}`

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

## Database Schema

The first Alembic migration creates:
- `users`
- `stocks`
- `stock_prices`
- `watchlist_items`
- `portfolio_holdings`
- `ai_summaries`

Key relationships:
- A user has many watchlist items.
- A user has many portfolio holdings.
- A user has many AI summaries.
- A stock has many historical price records.
- Watchlist items and holdings connect users to stocks.

Phase 2 adds `stocks.current_price` so portfolio analytics can calculate mock current value and unrealized gain/loss before live market data ingestion exists.

## Local Development

### 1. Start PostgreSQL

```bash
docker compose up -d postgres
```

The Compose service publishes PostgreSQL on `localhost:5433` to avoid colliding with a system PostgreSQL instance on `5432`.

### 2. Backend setup

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
python scripts/seed_stocks.py
uvicorn app.main:app --reload
```

Backend URLs:
- API: `http://localhost:8000`
- Health: `http://localhost:8000/health`
- Swagger docs: `http://localhost:8000/docs`

### 3. Frontend setup

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:
- `http://localhost:5173`

## Environment Configuration

Backend:
- `backend/.env.example`
- `backend/.env`

Frontend:
- `frontend/.env.example`
- `frontend/.env`

The frontend reads `VITE_API_BASE_URL` and the backend reads `DATABASE_URL`, JWT placeholders, API version, and CORS origins. The default local `DATABASE_URL` is `postgresql://postgres:postgres@localhost:5433/marketmind`, and CORS allows both `localhost:5173` and `127.0.0.1:5173`.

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
```

Playwright foundation:

```bash
cd frontend
npm run test:e2e
```

## API Testing Collection

A Postman-compatible collection is available at `docs/marketmind-api.postman_collection.json`.

Use collection variables:
- `base_url = http://localhost:8000`
- `token = <JWT copied from POST /auth/login>`

## Phase 2 Completion Criteria

Phase 2 is complete when:

1. PostgreSQL is running.
2. Alembic migrations have created the initial schema.
3. Seeded stocks are available.
4. A user can register and log in.
5. Protected routes redirect unauthenticated users.
6. A user can search for `AAPL`.
7. A user can add and remove `AAPL` from the watchlist.
8. A user can add, edit, and delete a portfolio holding.
9. Portfolio analytics update after mutations.
10. Dashboard cards and watchlist previews reflect user data.

## Resume-Style Summary

Built the core MVP of a full-stack financial analytics platform using React, TypeScript, FastAPI, PostgreSQL, SQLAlchemy, and JWT authentication, enabling users to search stocks, manage personalized watchlists, create mock portfolio holdings, and view portfolio analytics through a responsive dashboard UI.
