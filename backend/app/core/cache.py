import functools
import hashlib
import json
import logging
from collections.abc import Callable

from flask import Flask

logger = logging.getLogger(__name__)


class CacheManager:
    _client = None

    @classmethod
    def init_app(cls, app: Flask) -> None:
        redis_url = app.config.get("REDIS_URL", "")
        if redis_url:
            try:
                import redis as redis_lib

                cls._client = redis_lib.from_url(redis_url, decode_responses=True)
                cls._client.ping()
                app.logger.info("Redis cache connected")
            except Exception as e:
                app.logger.warning("Redis unavailable, using local cache: %s", e)
                cls._client = None
        else:
            cls._client = None

    @classmethod
    def get(cls, key: str) -> str | None:
        if cls._client:
            try:
                return cls._client.get(key)
            except Exception:
                return None
        return None

    @classmethod
    def set(cls, key: str, value: str, ttl: int = 300) -> bool:
        if cls._client:
            try:
                return cls._client.setex(key, ttl, value)
            except Exception:
                return False
        return False

    @classmethod
    def delete(cls, key: str) -> bool:
        if cls._client:
            try:
                return bool(cls._client.delete(key))
            except Exception:
                return False
        return False

    @classmethod
    def make_key(cls, prefix: str, *args, **kwargs) -> str:
        raw = f"{prefix}:{':'.join(str(a) for a in args)}:{json.dumps(kwargs, sort_keys=True)}"
        return hashlib.md5(raw.encode()).hexdigest()

    @classmethod
    def cached(cls, ttl: int = 300):
        def decorator(func: Callable) -> Callable:
            @functools.wraps(func)
            def wrapper(*args, **kwargs):
                if not cls._client:
                    return func(*args, **kwargs)
                key = cls.make_key(func.__name__, *args, **kwargs)
                cached = cls.get(key)
                if cached is not None:
                    try:
                        return json.loads(cached)
                    except (json.JSONDecodeError, TypeError):
                        pass
                result = func(*args, **kwargs)
                try:
                    cls.set(key, json.dumps(result), ttl=ttl)
                except (TypeError, ValueError):
                    pass
                return result
            return wrapper
        return decorator
