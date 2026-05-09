from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict

from app.schemas.stock import StockRead


class WatchlistItemRead(BaseModel):
    id: int
    user_id: int
    stock_id: int
    created_at: datetime
    stock: Optional[StockRead] = None

    model_config = ConfigDict(from_attributes=True)
