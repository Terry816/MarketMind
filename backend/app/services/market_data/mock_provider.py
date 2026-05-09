from __future__ import annotations

from datetime import date, timedelta
from decimal import Decimal

from app.services.market_data.base import CompanyProfile, HistoricalPrice, MarketDataProvider


class MockProvider(MarketDataProvider):
    name = "mock"

    def get_company_profile(self, ticker: str) -> CompanyProfile:
        normalized_ticker = ticker.upper()
        return {
            "ticker": normalized_ticker,
            "company_name": f"{normalized_ticker} Demo Company",
            "exchange": "NASDAQ",
            "currency": "USD",
            "sector": "Technology",
            "industry": "Software",
            "country": "United States",
            "website": "https://example.com",
            "description": f"{normalized_ticker} demo company profile for offline development and tests.",
            "market_cap": 1_000_000_000,
            "current_price": Decimal("125.00"),
            "previous_close": Decimal("123.00"),
            "fifty_two_week_high": Decimal("150.00"),
            "fifty_two_week_low": Decimal("90.00"),
            "data_provider": self.name,
        }

    def get_historical_prices(self, ticker: str, period: str = "1y") -> list[HistoricalPrice]:
        today = date.today()
        prices: list[HistoricalPrice] = []
        for offset in range(30):
            close = Decimal("100.00") + Decimal(offset)
            prices.append(
                {
                    "date": today - timedelta(days=29 - offset),
                    "open": close - Decimal("1.00"),
                    "high": close + Decimal("2.00"),
                    "low": close - Decimal("2.00"),
                    "close": close,
                    "adjusted_close": close,
                    "volume": 1_000_000 + offset,
                }
            )
        return prices

    def get_current_quote(self, ticker: str) -> dict[str, Decimal]:
        return {"current_price": Decimal("125.00"), "previous_close": Decimal("123.00")}
