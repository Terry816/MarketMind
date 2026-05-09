from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict

from app.schemas.stock import StockResponse


class WatchlistItemRead(BaseModel):
    id: int
    user_id: int
    stock_id: int
    created_at: datetime
    stock: Optional[StockResponse] = None

    model_config = ConfigDict(from_attributes=True)


class WatchlistItemResponse(BaseModel):
    id: int
    stock: StockResponse
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
