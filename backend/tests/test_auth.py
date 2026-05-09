from fastapi.testclient import TestClient

from tests.helpers import auth_headers, login_user, register_user


def test_register_user_success(client: TestClient) -> None:
    response = client.post(
        "/auth/register",
        json={
            "email": "terry@example.com",
            "password": "password123",
            "first_name": "Terry",
            "last_name": "Kim",
        },
    )

    assert response.status_code == 201
    body = response.json()
    assert body["email"] == "terry@example.com"
    assert body["first_name"] == "Terry"
    assert "hashed_password" not in body


def test_register_duplicate_email_fails(client: TestClient) -> None:
    register_user(client)

    response = client.post(
        "/auth/register",
        json={
            "email": "terry@example.com",
            "password": "password123",
            "first_name": "Terry",
            "last_name": "Kim",
        },
    )

    assert response.status_code == 400


def test_login_success(client: TestClient) -> None:
    register_user(client)

    response = client.post(
        "/auth/login",
        json={"email": "terry@example.com", "password": "password123"},
    )

    assert response.status_code == 200
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]
    assert body["user"]["email"] == "terry@example.com"


def test_login_wrong_password_fails(client: TestClient) -> None:
    register_user(client)

    response = client.post(
        "/auth/login",
        json={"email": "terry@example.com", "password": "wrong-password"},
    )

    assert response.status_code == 401


def test_get_current_user_with_token(client: TestClient) -> None:
    register_user(client)
    token = login_user(client)

    response = client.get("/auth/me", headers=auth_headers(token))

    assert response.status_code == 200
    assert response.json()["email"] == "terry@example.com"


def test_get_current_user_without_token_fails(client: TestClient) -> None:
    response = client.get("/auth/me")

    assert response.status_code == 401
