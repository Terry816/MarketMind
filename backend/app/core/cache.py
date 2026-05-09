from __future__ import annotations

import json
import logging
from typing import Any, Optional

import redis
from redis import Redis
from redis.exceptions import RedisError

from app.core.config import settings

logger = logging.getLogger(__name__)

_redis_client: Optional[Redis] = None


def get_redis_client() -> Optional[Redis]:
    global _redis_client

    if not settings.REDIS_URL:
        return None

    if _redis_client is None:
        _redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)

    return _redis_client


def get_cache(key: str) -> Optional[Any]:
    client = get_redis_client()

    if client is None:
        return None

    try:
        raw_value = client.get(key)
    except RedisError as exc:
        logger.info("cache_unavailable", extra={"key": key, "error": str(exc)})
        return None

    if raw_value is None:
        logger.info("cache_miss", extra={"key": key})
        return None

    logger.info("cache_hit", extra={"key": key})
    return json.loads(raw_value)


def set_cache(key: str, value: Any, ttl_seconds: int) -> None:
    client = get_redis_client()

    if client is None:
        return

    try:
        client.setex(key, ttl_seconds, json.dumps(value, default=str))
    except RedisError as exc:
        logger.info("cache_set_failed", extra={"key": key, "error": str(exc)})


def delete_cache(key: str) -> None:
    client = get_redis_client()

    if client is None:
        return

    try:
        client.delete(key)
    except RedisError as exc:
        logger.info("cache_delete_failed", extra={"key": key, "error": str(exc)})


def delete_cache_pattern(pattern: str) -> None:
    client = get_redis_client()

    if client is None:
        return

    try:
        keys = list(client.scan_iter(match=pattern))
        if keys:
            client.delete(*keys)
    except RedisError as exc:
        logger.info("cache_pattern_delete_failed", extra={"pattern": pattern, "error": str(exc)})


def invalidate_stock_cache(ticker: str) -> None:
    normalized_ticker = ticker.upper()
    delete_cache(f"stock:profile:{normalized_ticker}")
    delete_cache(f"stock:prices:{normalized_ticker}:1y")
    delete_cache_pattern("portfolio:analytics:user:*")
