from fastapi import APIRouter, Depends, HTTPException, Query, status
from kombu.exceptions import OperationalError
from sqlalchemy import or_, select
from sqlalchemy.orm import Session

from app.core.cache import get_cache, invalidate_stock_cache, set_cache
from app.core.security import get_current_user
from app.db.session import get_db
from app.models.stock import Stock
from app.models.user import User
from app.schemas.stock import (
    StockAsyncSyncResponse,
    StockPriceResponse,
    StockResponse,
    StockSearchResponse,
    StockSyncResponse,
)
from app.services.market_data.base import MarketDataProviderError
from app.services.stock_ingestion_service import POPULAR_TICKERS, sync_stock_full
from app.tasks.stock_tasks import sync_stock_task

router = APIRouter()


@router.get("/search", response_model=list[StockSearchResponse])
def search_stocks(
    query: str = Query(min_length=1, max_length=100),
    limit: int = Query(default=20, ge=1, le=50),
    db: Session = Depends(get_db),
) -> list[Stock]:
    normalized_query = query.strip()
    search_pattern = f"%{normalized_query}%"

    return list(
        db.scalars(
            select(Stock)
            .where(
                or_(
                    Stock.ticker.ilike(search_pattern),
                    Stock.company_name.ilike(search_pattern),
                )
            )
            .order_by(Stock.ticker)
            .limit(limit)
        ).all()
    )


@router.get("/popular", response_model=list[StockSearchResponse])
def get_popular_stocks(db: Session = Depends(get_db)) -> list[Stock]:
    stocks = list(
        db.scalars(
            select(Stock)
            .where(Stock.ticker.in_(POPULAR_TICKERS))
            .order_by(Stock.ticker)
        ).all()
    )

    return stocks


@router.get("/{ticker}", response_model=StockResponse)
def get_stock_by_ticker(ticker: str, db: Session = Depends(get_db)) -> object:
    normalized_ticker = ticker.upper()
    cache_key = f"stock:profile:{normalized_ticker}"
    cached_stock = get_cache(cache_key)

    if cached_stock is not None:
        return cached_stock

    stock = db.scalar(select(Stock).where(Stock.ticker == normalized_ticker))

    if stock is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock {normalized_ticker} not found",
        )

    stock_payload = StockResponse.model_validate(stock).model_dump(mode="json")
    set_cache(cache_key, stock_payload, ttl_seconds=60 * 60 * 24)

    return stock_payload


@router.get("/{ticker}/prices", response_model=list[StockPriceResponse])
def get_stock_prices(
    ticker: str,
    range: str = Query(default="1y", pattern="^(1mo|3mo|6mo|1y|5y|max)$"),
    db: Session = Depends(get_db),
) -> list[dict[str, object]]:
    normalized_ticker = ticker.upper()
    cache_key = f"stock:prices:{normalized_ticker}:{range}"
    cached_prices = get_cache(cache_key)

    if cached_prices is not None:
        return cached_prices

    stock = db.scalar(select(Stock).where(Stock.ticker == normalized_ticker))
    if stock is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock {normalized_ticker} not found",
        )

    prices = [
        StockPriceResponse.model_validate(price).model_dump(mode="json")
        for price in sorted(stock.prices, key=lambda stock_price: stock_price.date)
    ]
    set_cache(cache_key, prices, ttl_seconds=60 * 30)

    return prices


@router.post("/{ticker}/sync", response_model=StockSyncResponse)
def sync_stock_data(
    ticker: str,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
) -> dict[str, object]:
    del current_user
    normalized_ticker = ticker.upper()

    try:
        result = sync_stock_full(db, normalized_ticker)
    except MarketDataProviderError as exc:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(exc),
        ) from exc

    invalidate_stock_cache(normalized_ticker)
    return result


@router.post("/{ticker}/sync-async", response_model=StockAsyncSyncResponse)
def sync_stock_data_async(
    ticker: str,
    current_user: User = Depends(get_current_user),
) -> StockAsyncSyncResponse:
    del current_user
    normalized_ticker = ticker.upper()
    try:
        task = sync_stock_task.delay(normalized_ticker)
    except OperationalError as exc:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Background worker broker is unavailable. Start Redis and retry.",
        ) from exc

    return StockAsyncSyncResponse(
        job_id=task.id,
        status="queued",
        message=f"Stock data refresh started for {normalized_ticker}",
    )
