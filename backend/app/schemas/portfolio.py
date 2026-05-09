from datetime import datetime
from decimal import Decimal
from typing import Optional

from pydantic import BaseModel, ConfigDict

from app.schemas.stock import StockRead


class PortfolioHoldingBase(BaseModel):
    stock_id: int
    shares: Decimal
    average_cost: Decimal


class PortfolioHoldingRead(PortfolioHoldingBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime
    stock: Optional[StockRead] = None

    model_config = ConfigDict(from_attributes=True)
