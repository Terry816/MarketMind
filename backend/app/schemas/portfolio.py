from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field

from app.schemas.stock import StockResponse


class PortfolioHoldingBase(BaseModel):
    shares: Decimal = Field(gt=0)
    average_cost: Decimal = Field(gt=0)


class PortfolioHoldingCreate(PortfolioHoldingBase):
    ticker: str = Field(min_length=1, max_length=20)


class PortfolioHoldingUpdate(PortfolioHoldingBase):
    pass


class PortfolioHoldingRead(PortfolioHoldingBase):
    id: int
    user_id: int
    stock_id: int
    created_at: datetime
    updated_at: datetime
    stock: Optional[StockResponse] = None

    model_config = ConfigDict(from_attributes=True)


class PortfolioHoldingResponse(BaseModel):
    id: int
    stock: StockResponse
    shares: float
    average_cost: float
    current_price: float
    total_cost: float
    current_value: float
    unrealized_gain_loss: float
    unrealized_gain_loss_percent: float
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class PortfolioAllocationItem(BaseModel):
    ticker: str
    company_name: str
    current_value: float
    allocation_percent: float


class PortfolioPerformanceItem(BaseModel):
    ticker: str
    company_name: str
    unrealized_gain_loss: float
    unrealized_gain_loss_percent: float


class PortfolioAnalyticsResponse(BaseModel):
    total_invested: float
    total_current_value: float
    total_unrealized_gain_loss: float
    total_unrealized_gain_loss_percent: float
    holdings_count: int
    allocation: list[PortfolioAllocationItem]
    top_winner: Optional[PortfolioPerformanceItem] = None
    top_loser: Optional[PortfolioPerformanceItem] = None
