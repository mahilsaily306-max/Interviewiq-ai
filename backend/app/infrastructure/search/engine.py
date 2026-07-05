import logging

logger = logging.getLogger(__name__)


class SearchEngine:
    _enabled = False

    @classmethod
    def init_app(cls, app) -> None:
        cls._enabled = bool(app.config.get("REDIS_URL"))
        if cls._enabled:
            logger.info("Search engine initialized")

    @classmethod
    def index(cls, model: str, pk: int, data: dict) -> None:
        if not cls._enabled:
            return

    @classmethod
    def search(cls, model: str, query: str, limit: int = 10) -> list:
        return []

    @classmethod
    def remove(cls, model: str, pk: int) -> None:
        pass
