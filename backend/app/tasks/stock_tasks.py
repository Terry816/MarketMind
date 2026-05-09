from app.db.database import SessionLocal
from app.services.stock_ingestion_service import sync_stock_full
from app.tasks.celery_app import celery_app


@celery_app.task(name="stock.sync")
def sync_stock_task(ticker: str, period: str = "1y") -> dict[str, object]:
    with SessionLocal() as db:
        return sync_stock_full(db, ticker, period=period)
