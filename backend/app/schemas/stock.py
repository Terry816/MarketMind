from datetime import date, datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict


class StockBase(BaseModel):
    ticker: str
    company_name: str
    exchange: Optional[str] = None
    sector: Optional[str] = None
    industry: Optional[str] = None
    description: Optional[str] = None
    current_price: Decimal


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
