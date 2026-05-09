"""Security helpers reserved for Phase 2 JWT authentication."""

from app.core.config import settings


def get_jwt_settings() -> dict[str, object]:
    return {
        "secret_key": settings.JWT_SECRET_KEY,
        "algorithm": settings.JWT_ALGORITHM,
        "access_token_expire_minutes": settings.ACCESS_TOKEN_EXPIRE_MINUTES,
    }
