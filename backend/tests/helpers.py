from decimal import Decimal

from fastapi.testclient import TestClient
from sqlalchemy.orm import Session

from app.models.stock import Stock


def create_stock(
    db: Session,
    ticker: str = "AAPL",
    company_name: str = "Apple Inc.",
    current_price: Decimal = Decimal("190.00"),
) -> Stock:
    stock = Stock(
        ticker=ticker,
        company_name=company_name,
        exchange="NASDAQ",
        sector="Technology",
        industry="Consumer Electronics",
        description=f"{company_name} test description.",
        current_price=current_price,
    )
    db.add(stock)
    db.commit()
    db.refresh(stock)
    return stock


def register_user(
    client: TestClient,
    email: str = "terry@example.com",
    password: str = "password123",
) -> dict[str, object]:
    response = client.post(
        "/auth/register",
        json={
            "email": email,
            "password": password,
            "first_name": "Terry",
            "last_name": "Kim",
        },
    )
    assert response.status_code == 201
    return response.json()


def login_user(
    client: TestClient,
    email: str = "terry@example.com",
    password: str = "password123",
) -> str:
    response = client.post(
        "/auth/login",
        json={"email": email, "password": password},
    )
    assert response.status_code == 200
    return str(response.json()["access_token"])


def auth_headers(token: str) -> dict[str, str]:
    return {"Authorization": f"Bearer {token}"}
