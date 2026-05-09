from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from tests.helpers import create_stock


def test_search_stocks_by_ticker(client: TestClient, db_session: Session) -> None:
    create_stock(db_session, ticker="AAPL", company_name="Apple Inc.")

    response = client.get("/stocks/search", params={"query": "AAP"})

    assert response.status_code == 200
    assert response.json()[0]["ticker"] == "AAPL"


def test_search_stocks_by_company_name(client: TestClient, db_session: Session) -> None:
    create_stock(db_session, ticker="AAPL", company_name="Apple Inc.")

    response = client.get("/stocks/search", params={"query": "apple"})

    assert response.status_code == 200
    assert response.json()[0]["company_name"] == "Apple Inc."


def test_get_stock_by_ticker(client: TestClient, db_session: Session) -> None:
    create_stock(db_session, ticker="AAPL")

    response = client.get("/stocks/AAPL")

    assert response.status_code == 200
    assert response.json()["ticker"] == "AAPL"


def test_get_missing_stock_returns_404(client: TestClient) -> None:
    response = client.get("/stocks/MISSING")

    assert response.status_code == 404
