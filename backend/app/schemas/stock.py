from datetime import date, datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict


class StockBase(BaseModel):
    ticker: str
    company_name: str
    exchange: Optional[str] = None
    currency: Optional[str] = None
    sector: Optional[str] = None
    industry: Optional[str] = None
    country: Optional[str] = None
    website: Optional[str] = None
    description: Optional[str] = None
    market_cap: Optional[int] = None
    current_price: Decimal
    previous_close: Optional[Decimal] = None
    fifty_two_week_high: Optional[Decimal] = None
    fifty_two_week_low: Optional[Decimal] = None
    data_provider: Optional[str] = None
    last_profile_sync_at: Optional[datetime] = None
    last_price_sync_at: Optional[datetime] = None


class StockRead(StockBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class StockResponse(StockRead):
    pass


class StockSearchResponse(StockRead):
    pass


class StockPriceRead(BaseModel):
    id: int
    stock_id: int
    date: date
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    adjusted_close: Optional[Decimal] = None
    volume: Optional[int] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class StockPriceResponse(BaseModel):
    date: date
    open: Decimal
    high: Decimal
    low: Decimal
    close: Decimal
    adjusted_close: Optional[Decimal] = None
    volume: Optional[int] = None

    model_config = ConfigDict(from_attributes=True)


class StockSyncResponse(BaseModel):
    ticker: str
    profile_synced: bool
    price_rows_synced: int
    provider: str


class StockAsyncSyncResponse(BaseModel):
    job_id: str
    status: str
    message: str
