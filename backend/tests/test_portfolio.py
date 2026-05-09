from decimal import Decimal

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from tests.helpers import auth_headers, create_stock, login_user, register_user


def test_add_portfolio_holding(client: TestClient, db_session: Session) -> None:
    create_stock(db_session, ticker="AAPL", current_price=Decimal("190.00"))
    register_user(client)
    token = login_user(client)

    response = client.post(
        "/portfolio/holdings",
        json={"ticker": "AAPL", "shares": 10, "average_cost": 175},
        headers=auth_headers(token),
    )

    assert response.status_code == 201
    body = response.json()
    assert body["stock"]["ticker"] == "AAPL"
    assert body["total_cost"] == 1750.0
    assert body["current_value"] == 1900.0
    assert body["unrealized_gain_loss"] == 150.0


def test_get_portfolio_holdings(client: TestClient, db_session: Session) -> None:
    create_stock(db_session, ticker="AAPL")
    register_user(client)
    token = login_user(client)
    client.post(
        "/portfolio/holdings",
        json={"ticker": "AAPL", "shares": 10, "average_cost": 175},
        headers=auth_headers(token),
    )

    response = client.get("/portfolio/holdings", headers=auth_headers(token))

    assert response.status_code == 200
    assert response.json()[0]["stock"]["ticker"] == "AAPL"


def test_update_portfolio_holding(client: TestClient, db_session: Session) -> None:
    create_stock(db_session, ticker="AAPL")
    register_user(client)
    token = login_user(client)
    created = client.post(
        "/portfolio/holdings",
        json={"ticker": "AAPL", "shares": 10, "average_cost": 175},
        headers=auth_headers(token),
    ).json()

    response = client.put(
        f"/portfolio/holdings/{created['id']}",
        json={"shares": 12, "average_cost": 180},
        headers=auth_headers(token),
    )

    assert response.status_code == 200
    assert response.json()["shares"] == 12.0
    assert response.json()["average_cost"] == 180.0


def test_delete_portfolio_holding(client: TestClient, db_session: Session) -> None:
    create_stock(db_session, ticker="AAPL")
    register_user(client)
    token = login_user(client)
    created = client.post(
        "/portfolio/holdings",
        json={"ticker": "AAPL", "shares": 10, "average_cost": 175},
        headers=auth_headers(token),
    ).json()

    response = client.delete(
        f"/portfolio/holdings/{created['id']}",
        headers=auth_headers(token),
    )

    assert response.status_code == 200
    assert response.json()["message"] == "AAPL removed from portfolio"


def test_portfolio_analytics_calculation(client: TestClient, db_session: Session) -> None:
    create_stock(db_session, ticker="AAPL", current_price=Decimal("190.00"))
    create_stock(db_session, ticker="MSFT", company_name="Microsoft Corporation", current_price=Decimal("420.00"))
    register_user(client)
    token = login_user(client)
    client.post(
        "/portfolio/holdings",
        json={"ticker": "AAPL", "shares": 10, "average_cost": 175},
        headers=auth_headers(token),
    )
    client.post(
        "/portfolio/holdings",
        json={"ticker": "MSFT", "shares": 5, "average_cost": 300},
        headers=auth_headers(token),
    )

    response = client.get("/portfolio/analytics", headers=auth_headers(token))

    assert response.status_code == 200
    body = response.json()
    assert body["total_invested"] == 3250.0
    assert body["total_current_value"] == 4000.0
    assert body["total_unrealized_gain_loss"] == 750.0
    assert body["holdings_count"] == 2
    assert body["top_winner"]["ticker"] == "MSFT"


def test_empty_portfolio_analytics_returns_zero_summary(client: TestClient) -> None:
    register_user(client)
    token = login_user(client)

    response = client.get("/portfolio/analytics", headers=auth_headers(token))

    assert response.status_code == 200
    body = response.json()
    assert body["total_invested"] == 0.0
    assert body["total_current_value"] == 0.0
    assert body["total_unrealized_gain_loss"] == 0.0
    assert body["holdings_count"] == 0
    assert body["allocation"] == []
    assert body["top_winner"] is None
    assert body["top_loser"] is None


def test_user_cannot_access_other_users_holding(client: TestClient, db_session: Session) -> None:
    create_stock(db_session, ticker="AAPL")
    register_user(client, email="terry@example.com")
    token_one = login_user(client, email="terry@example.com")
    created = client.post(
        "/portfolio/holdings",
        json={"ticker": "AAPL", "shares": 10, "average_cost": 175},
        headers=auth_headers(token_one),
    ).json()

    register_user(client, email="other@example.com")
    token_two = login_user(client, email="other@example.com")

    response = client.put(
        f"/portfolio/holdings/{created['id']}",
        json={"shares": 2, "average_cost": 100},
        headers=auth_headers(token_two),
    )

    assert response.status_code == 404
