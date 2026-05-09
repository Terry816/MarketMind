from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.stock import Stock, StockPrice
from app.services.market_data.mock_provider import MockProvider
from app.services.stock_ingestion_service import sync_stock_full


def test_sync_stock_full_upserts_profile_and_prices(db_session: Session, monkeypatch) -> None:
    monkeypatch.setattr(
        "app.services.stock_ingestion_service.get_market_data_provider",
        lambda: MockProvider(),
    )

    result = sync_stock_full(db_session, "demo")

    stock = db_session.scalar(select(Stock).where(Stock.ticker == "DEMO"))
    price_count = db_session.query(StockPrice).filter(StockPrice.stock_id == stock.id).count() if stock else 0

    assert result == {
        "ticker": "DEMO",
        "profile_synced": True,
        "price_rows_synced": 30,
        "provider": "mock",
    }
    assert stock is not None
    assert stock.company_name == "DEMO Demo Company"
    assert stock.data_provider == "mock"
    assert price_count == 30


def test_get_stock_prices_returns_time_series(client, db_session: Session, monkeypatch) -> None:
    monkeypatch.setattr(
        "app.services.stock_ingestion_service.get_market_data_provider",
        lambda: MockProvider(),
    )
    sync_stock_full(db_session, "demo")

    response = client.get("/stocks/DEMO/prices")

    assert response.status_code == 200
    body = response.json()
    assert len(body) == 30
    assert body[0]["date"] < body[-1]["date"]
    assert "close" in body[0]
