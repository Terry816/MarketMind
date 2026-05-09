# MarketMind AI

MarketMind AI is a full-stack financial analytics and AI research platform. The long-term product lets users search stocks, save watchlists, track a mock portfolio, analyze portfolio allocation and risk exposure, ingest market data, cache expensive API results, and generate AI-assisted stock and portfolio summaries.

This repository currently implements **Phase 1: Project Foundation and System Architecture**. The app is intentionally an empty but professional foundation: React and FastAPI run locally, PostgreSQL is provisioned through Docker Compose, the backend has a layered architecture, Alembic owns the schema, and the frontend calls a real `/health` endpoint that verifies database connectivity.

## Tech Stack

Frontend:
- React
- TypeScript
- Vite
- React Router
- Axios
- React Testing Library
- Playwright foundation

Backend:
- Python
- FastAPI
- Uvicorn
- Pydantic
- SQLAlchemy
- Alembic
- PostgreSQL driver through `psycopg2-binary`
- Pytest

Infrastructure:
- PostgreSQL
- Docker Compose
- GitHub Actions CI
- Environment-based configuration
- Structured JSON logging
- Health checks

Planned later phases:
- JWT authentication
- Stock search and company fundamentals
- Watchlists
- Mock portfolio tracking
- Historical price charts
- Pandas market-data ingestion
- Redis caching
- Background jobs with Celery or RQ
- AI-generated stock and portfolio summaries
- Dockerized AWS EC2 or ECS deployment

## Architecture

Local Phase 1 architecture:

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

## Phase 1 Backend Routes

Implemented:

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

Planned route groups are scaffolded for:
- Authentication
- Users
- Stocks
- Watchlist
- Portfolio
- AI Research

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

## Phase 1 Completion Criteria

Phase 1 is complete when:

1. PostgreSQL is running.
2. Alembic migrations have created the initial schema.
3. FastAPI runs at `http://localhost:8000`.
4. React runs at `http://localhost:5173`.
5. The frontend calls `GET /health`.
6. The backend checks PostgreSQL connectivity.
7. The frontend displays API and database status.

## Resume-Style Summary

Designed and initialized a modular full-stack financial analytics platform using React, TypeScript, FastAPI, PostgreSQL, SQLAlchemy, Alembic, and Docker Compose, establishing a scalable REST API architecture with environment-based configuration, health checks, structured logging, CI, and relational data modeling.
