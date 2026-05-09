from collections.abc import Generator

from fastapi.testclient import TestClient

from app.db.session import get_db
from app.main import app


class FakeSession:
    def execute(self, statement: object) -> int:
        return 1


def override_get_db() -> Generator[FakeSession, None, None]:
    yield FakeSession()


def test_health_check_returns_ok() -> None:
    app.dependency_overrides[get_db] = override_get_db
    client = TestClient(app)

    response = client.get("/health")

    app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "marketmind-api",
        "version": "0.1.0",
        "database": "connected",
    }
