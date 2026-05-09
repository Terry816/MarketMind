from app.tasks.celery_app import celery_app


@celery_app.task(name="ai.placeholder")
def ai_placeholder_task() -> dict[str, str]:
    return {"status": "ready"}
