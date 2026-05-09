from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import ai, auth, health, jobs, portfolio, stocks, users, watchlist
from app.core.config import settings
from app.core.logging import configure_logging


configure_logging()

app = FastAPI(
    title=settings.APP_NAME,
    description="Backend API for a full-stack financial analytics and AI research platform.",
    version=settings.API_VERSION,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/health", tags=["Health"])
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(stocks.router, prefix="/stocks", tags=["Stocks"])
app.include_router(watchlist.router, prefix="/watchlist", tags=["Watchlist"])
app.include_router(portfolio.router, prefix="/portfolio", tags=["Portfolio"])
app.include_router(ai.router, prefix="/ai", tags=["AI Research"])
app.include_router(jobs.router, prefix="/jobs", tags=["Jobs"])
