from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict


class AiSummaryRead(BaseModel):
    id: int
    user_id: int
    stock_id: Optional[int] = None
    summary_type: str
    prompt_version: str
    content: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
