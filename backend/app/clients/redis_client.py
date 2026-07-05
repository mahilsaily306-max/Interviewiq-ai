import logging

from flask import current_app

logger = logging.getLogger(__name__)


class RedisClient:
    _instance = None
    _client = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    @property
    def client(self):
        if self._client is None:
            url = current_app.config.get("REDIS_URL", "")
            if url:
                try:
                    import redis as r
                    self._client = r.from_url(url, decode_responses=True)
                    self._client.ping()
                except Exception as e:
                    logger.warning("Redis unavailable: %s", e)
                    self._client = None
        return self._client

    def get(self, key: str):
        return self.client.get(key) if self.client else None

    def set(self, key: str, value: str, ttl: int = 300) -> None:
        if self.client:
            self.client.setex(key, ttl, value)

    def delete(self, key: str) -> None:
        if self.client:
            self.client.delete(key)
