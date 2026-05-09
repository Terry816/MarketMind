from typing import Optional

from pydantic import BaseModel


class JobStatusResponse(BaseModel):
    job_id: str
    status: str
    result: Optional[dict[str, object]] = None
    error: Optional[str] = None
