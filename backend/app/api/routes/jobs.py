from celery.result import AsyncResult
from fastapi import APIRouter

from app.schemas.job import JobStatusResponse
from app.tasks.celery_app import celery_app

router = APIRouter()


@router.get("/{job_id}", response_model=JobStatusResponse)
def get_job_status(job_id: str) -> JobStatusResponse:
    result = AsyncResult(job_id, app=celery_app)

    if result.failed():
        return JobStatusResponse(job_id=job_id, status=result.status, error=str(result.result))

    if result.successful():
        task_result = result.result if isinstance(result.result, dict) else {"value": result.result}
        return JobStatusResponse(job_id=job_id, status=result.status, result=task_result)

    return JobStatusResponse(job_id=job_id, status=result.status)
