from __future__ import annotations

from abc import ABC, abstractmethod
from datetime import date
from decimal import Decimal
from typing import Optional, TypedDict


class MarketDataProviderError(Exception):
    pass


class CompanyProfile(TypedDict, total=False):
    ticker: str
    company_name: str
    exchange: Optional[str]
    currency: Optional[str]
    sector: Optional[str]
    industry: Optional[str]
    country: Optional[str]
    website: Optional[str]
    description: Optional[str]
    market_cap: Optional[int]
    current_price: Optional[Decimal]
    previous_close: Optional[Decimal]
    fifty_two_week_high: Optional[Decimal]
    fifty_two_week_low: Optional[Decimal]
    data_provider: str


class HistoricalPrice(TypedDict, total=False):
    date: date
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    adjusted_close: Optional[Decimal]
    volume: Optional[int]


class MarketDataProvider(ABC):
    name: str

    @abstractmethod
    def get_company_profile(self, ticker: str) -> CompanyProfile:
        raise NotImplementedError

    @abstractmethod
    def get_historical_prices(self, ticker: str, period: str = "1y") -> list[HistoricalPrice]:
        raise NotImplementedError

    @abstractmethod
    def get_current_quote(self, ticker: str) -> dict[str, Optional[Decimal]]:
        raise NotImplementedError
