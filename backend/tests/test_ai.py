from decimal import Decimal

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from tests.helpers import auth_headers, create_stock, login_user, register_user


def _mock_llm_response(prompt: str) -> tuple[str, str]:
    del prompt
    return "## Business Overview\nMock educational summary.", "test-model"


def test_stock_ai_summary_route_stores_and_returns_latest(
    client: TestClient,
    db_session: Session,
    monkeypatch,
) -> None:
    create_stock(db_session, ticker="AAPL", current_price=Decimal("190.00"))
    register_user(client)
    token = login_user(client)
    monkeypatch.setattr("app.services.ai_service._call_llm", _mock_llm_response)

    created = client.post("/ai/stocks/AAPL/summary", headers=auth_headers(token))
    latest = client.get("/ai/stocks/AAPL/summary", headers=auth_headers(token))

    assert created.status_code == 200
    assert created.json()["summary_type"] == "stock_summary"
    assert created.json()["model"] == "test-model"
    assert latest.status_code == 200
    assert latest.json()["content"] == "## Business Overview\nMock educational summary."


def test_portfolio_ai_summary_route_stores_and_returns_latest(
    client: TestClient,
    db_session: Session,
    monkeypatch,
) -> None:
    create_stock(db_session, ticker="AAPL", current_price=Decimal("190.00"))
    register_user(client)
    token = login_user(client)
    client.post(
        "/portfolio/holdings",
        json={"ticker": "AAPL", "shares": 10, "average_cost": 175},
        headers=auth_headers(token),
    )
    monkeypatch.setattr("app.services.ai_service._call_llm", _mock_llm_response)

    created = client.post("/ai/portfolio/summary", headers=auth_headers(token))
    latest = client.get("/ai/portfolio/summary", headers=auth_headers(token))

    assert created.status_code == 200
    assert created.json()["summary_type"] == "portfolio_summary"
    assert created.json()["stock_id"] is None
    assert latest.status_code == 200
    assert latest.json()["content"] == "## Business Overview\nMock educational summary."
