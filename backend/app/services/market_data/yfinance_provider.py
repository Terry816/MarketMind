from __future__ import annotations

from datetime import date
from decimal import Decimal, InvalidOperation
from typing import Any, Optional

from app.services.market_data.base import CompanyProfile, HistoricalPrice, MarketDataProvider, MarketDataProviderError


def _decimal(value: Any) -> Optional[Decimal]:
    if value is None:
        return None

    try:
        if str(value).lower() in {"nan", "none"}:
            return None
        return Decimal(str(value))
    except (InvalidOperation, ValueError):
        return None


def _int(value: Any) -> Optional[int]:
    if value is None:
        return None

    try:
        if str(value).lower() in {"nan", "none"}:
            return None
        return int(value)
    except (TypeError, ValueError):
        return None


class YFinanceProvider(MarketDataProvider):
    name = "yfinance"

    def get_company_profile(self, ticker: str) -> CompanyProfile:
        try:
            import yfinance as yf
        except ImportError as exc:
            raise MarketDataProviderError("yfinance is not installed") from exc

        normalized_ticker = ticker.upper()
        yf_ticker = yf.Ticker(normalized_ticker)
        info = yf_ticker.info or {}

        company_name = info.get("longName") or info.get("shortName") or info.get("displayName")
        if not company_name:
            raise MarketDataProviderError(f"No company profile found for {normalized_ticker}")

        current_price = (
            _decimal(info.get("currentPrice"))
            or _decimal(info.get("regularMarketPrice"))
            or _decimal(info.get("previousClose"))
            or Decimal("0")
        )

        return {
            "ticker": normalized_ticker,
            "company_name": str(company_name),
            "exchange": info.get("exchange") or info.get("fullExchangeName"),
            "currency": info.get("currency"),
            "sector": info.get("sector"),
            "industry": info.get("industry"),
            "country": info.get("country"),
            "website": info.get("website"),
            "description": info.get("longBusinessSummary"),
            "market_cap": _int(info.get("marketCap")),
            "current_price": current_price,
            "previous_close": _decimal(info.get("previousClose")),
            "fifty_two_week_high": _decimal(info.get("fiftyTwoWeekHigh")),
            "fifty_two_week_low": _decimal(info.get("fiftyTwoWeekLow")),
            "data_provider": self.name,
        }

    def get_historical_prices(self, ticker: str, period: str = "1y") -> list[HistoricalPrice]:
        try:
            import yfinance as yf
        except ImportError as exc:
            raise MarketDataProviderError("yfinance is not installed") from exc

        normalized_ticker = ticker.upper()
        history = yf.Ticker(normalized_ticker).history(period=period, interval="1d", auto_adjust=False)

        if history.empty:
            raise MarketDataProviderError(f"No historical prices found for {normalized_ticker}")

        prices: list[HistoricalPrice] = []
        for index, row in history.iterrows():
            open_price = _decimal(row.get("Open"))
            high_price = _decimal(row.get("High"))
            low_price = _decimal(row.get("Low"))
            close_price = _decimal(row.get("Close"))

            if open_price is None or high_price is None or low_price is None or close_price is None:
                continue

            price_date = index.date() if hasattr(index, "date") else date.fromisoformat(str(index)[:10])

            prices.append(
                {
                    "date": price_date,
                    "open": open_price,
                    "high": high_price,
                    "low": low_price,
                    "close": close_price,
                    "adjusted_close": _decimal(row.get("Adj Close")),
                    "volume": _int(row.get("Volume")),
                }
            )

        return prices

    def get_current_quote(self, ticker: str) -> dict[str, Optional[Decimal]]:
        profile = self.get_company_profile(ticker)
        return {
            "current_price": profile.get("current_price"),
            "previous_close": profile.get("previous_close"),
        }
