from datetime import datetime
from typing import Optional

from pydantic import BaseModel


class PipelineStatusBase(BaseModel):
    pipeline_name: str
    status: str
    duration: str
    error_message: Optional[str] = None
    timestamp: datetime


class PipelineStatusCreate(PipelineStatusBase):
    pass


class PipelineStatusResponse(PipelineStatusBase):
    id: int

    class Config:
        from_attributes = True