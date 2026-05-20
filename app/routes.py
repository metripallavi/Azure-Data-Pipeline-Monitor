from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.models import PipelineStatus
from app.schemas import (
    PipelineStatusCreate,
    PipelineStatusResponse
)

router = APIRouter()


@router.get("/")
def read_root():
    return {
        "message": "Welcome"
    }


@router.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@router.post(
    "/pipeline/status",
    response_model=PipelineStatusResponse
)
def create_pipeline_status(
    payload: PipelineStatusCreate,
    db: Session = Depends(get_db)
):
    pipeline_status = PipelineStatus(
        pipeline_name=payload.pipeline_name,
        status=payload.status,
        duration=payload.duration,
        error_message=payload.error_message,
        timestamp=payload.timestamp
    )

    db.add(pipeline_status)
    db.commit()
    db.refresh(pipeline_status)

    return pipeline_status


@router.get(
    "/pipelines",
    response_model=list[PipelineStatusResponse]
)
def get_pipelines(
    db: Session = Depends(get_db)
):
    return db.query(PipelineStatus).all()


@router.get(
    "/pipelines/failed",
    response_model=list[PipelineStatusResponse]
)
def get_failed_pipelines(
    db: Session = Depends(get_db)
):
    return (
        db.query(PipelineStatus)
        .filter(PipelineStatus.status == "Failed")
        .all()
    )