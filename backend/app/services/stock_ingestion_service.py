from __future__ import annotations

from datetime import datetime, timezone
from decimal import Decimal
from typing import Optional

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.cache import invalidate_stock_cache
from app.core.config import settings
from app.models.stock import Stock, StockPrice
from app.services.market_data import MarketDataProvider, MarketDataProviderError, MockProvider, YFinanceProvider


POPULAR_TICKERS = [
    "AAPL",
    "MSFT",
    "GOOGL",
    "AMZN",
    "NVDA",
    "META",
    "TSLA",
    "JPM",
    "V",
    "MA",
    "COST",
    "WMT",
    "HD",
    "UNH",
    "LLY",
    "AVGO",
    "AMD",
    "NFLX",
    "CRM",
    "ORCL",
]


def get_market_data_provider(provider_name: Optional[str] = None) -> MarketDataProvider:
    selected_provider = (provider_name or settings.MARKET_DATA_PROVIDER).lower()

    if selected_provider == "mock":
        return MockProvider()

    return YFinanceProvider()


def sync_stock_profile(db: Session, ticker: str, provider: Optional[MarketDataProvider] = None) -> Stock:
    market_data_provider = provider or get_market_data_provider()
    normalized_ticker = ticker.upper()
    profile = market_data_provider.get_company_profile(normalized_ticker)

    company_name = profile.get("company_name")
    if not company_name:
        raise MarketDataProviderError(f"No valid company profile returned for {normalized_ticker}")

    stock = db.scalar(select(Stock).where(Stock.ticker == normalized_ticker))
    if stock is None:
        stock = Stock(
            ticker=normalized_ticker,
            company_name=str(company_name),
            current_price=profile.get("current_price") or Decimal("0"),
        )
        db.add(stock)

    stock.company_name = str(company_name)
    stock.exchange = profile.get("exchange")
    stock.currency = profile.get("currency")
    stock.sector = profile.get("sector")
    stock.industry = profile.get("industry")
    stock.country = profile.get("country")
    stock.website = profile.get("website")
    stock.description = profile.get("description")
    stock.market_cap = profile.get("market_cap")
    stock.current_price = profile.get("current_price") or stock.current_price or Decimal("0")
    stock.previous_close = profile.get("previous_close")
    stock.fifty_two_week_high = profile.get("fifty_two_week_high")
    stock.fifty_two_week_low = profile.get("fifty_two_week_low")
    stock.data_provider = market_data_provider.name
    stock.last_profile_sync_at = datetime.now(timezone.utc)

    db.commit()
    db.refresh(stock)
    invalidate_stock_cache(normalized_ticker)

    return stock


def sync_stock_prices(
    db: Session,
    ticker: str,
    period: str = "1y",
    provider: Optional[MarketDataProvider] = None,
) -> int:
    market_data_provider = provider or get_market_data_provider()
    normalized_ticker = ticker.upper()
    stock = db.scalar(select(Stock).where(Stock.ticker == normalized_ticker))

    if stock is None:
        stock = sync_stock_profile(db, normalized_ticker, market_data_provider)

    prices = market_data_provider.get_historical_prices(normalized_ticker, period=period)
    rows_synced = 0

    for price in prices:
        price_date = price["date"]
        existing_price = db.scalar(
            select(StockPrice).where(
                StockPrice.stock_id == stock.id,
                StockPrice.date == price_date,
            )
        )

        if existing_price is None:
            existing_price = StockPrice(
                stock_id=stock.id,
                date=price_date,
                open=price["open"],
                high=price["high"],
                low=price["low"],
                close=price["close"],
            )
            db.add(existing_price)

        existing_price.open = price["open"]
        existing_price.high = price["high"]
        existing_price.low = price["low"]
        existing_price.close = price["close"]
        existing_price.adjusted_close = price.get("adjusted_close")
        existing_price.volume = price.get("volume")
        rows_synced += 1

    if prices:
        latest_price = prices[-1]
        stock.current_price = latest_price.get("adjusted_close") or latest_price["close"]

    stock.last_price_sync_at = datetime.now(timezone.utc)
    stock.data_provider = market_data_provider.name
    db.commit()
    invalidate_stock_cache(normalized_ticker)

    return rows_synced


def sync_stock_full(db: Session, ticker: str, period: str = "1y") -> dict[str, object]:
    provider = get_market_data_provider()
    stock = sync_stock_profile(db, ticker, provider)
    price_rows_synced = sync_stock_prices(db, ticker, period=period, provider=provider)

    return {
        "ticker": stock.ticker,
        "profile_synced": True,
        "price_rows_synced": price_rows_synced,
        "provider": provider.name,
    }


def bulk_sync_stocks(db: Session, tickers: list[str], period: str = "1y") -> list[dict[str, object]]:
    return [sync_stock_full(db, ticker, period=period) for ticker in tickers]
