from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from tests.helpers import auth_headers, create_stock, login_user, register_user


def test_add_stock_to_watchlist(client: TestClient, db_session: Session) -> None:
    create_stock(db_session, ticker="AAPL")
    register_user(client)
    token = login_user(client)

    response = client.post("/watchlist/AAPL", headers=auth_headers(token))

    assert response.status_code == 201
    assert response.json()["stock"]["ticker"] == "AAPL"


def test_get_watchlist(client: TestClient, db_session: Session) -> None:
    create_stock(db_session, ticker="AAPL")
    register_user(client)
    token = login_user(client)
    client.post("/watchlist/AAPL", headers=auth_headers(token))

    response = client.get("/watchlist", headers=auth_headers(token))

    assert response.status_code == 200
    assert response.json()[0]["stock"]["ticker"] == "AAPL"


def test_remove_stock_from_watchlist(client: TestClient, db_session: Session) -> None:
    create_stock(db_session, ticker="AAPL")
    register_user(client)
    token = login_user(client)
    client.post("/watchlist/AAPL", headers=auth_headers(token))

    response = client.delete("/watchlist/AAPL", headers=auth_headers(token))

    assert response.status_code == 200
    assert response.json()["message"] == "AAPL removed from watchlist"


def test_cannot_add_missing_stock(client: TestClient) -> None:
    register_user(client)
    token = login_user(client)

    response = client.post("/watchlist/MISSING", headers=auth_headers(token))

    assert response.status_code == 404


def test_watchlist_requires_auth(client: TestClient) -> None:
    response = client.get("/watchlist")

    assert response.status_code == 401
