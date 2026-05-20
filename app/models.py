from datetime import datetime

from sqlalchemy import Column, Integer, String, DateTime

from app.database import Base


class PipelineStatus(Base):
    __tablename__ = "pipeline_status"

    id = Column(Integer, primary_key=True, index=True)
    pipeline_name = Column(String, nullable=False, index=True)
    status = Column(String, nullable=False)
    duration = Column(String, nullable=False)
    error_message = Column(String, nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)