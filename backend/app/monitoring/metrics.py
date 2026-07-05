import logging

logger = logging.getLogger(__name__)


class MetricsCollector:
    _counters = {}

    @classmethod
    def increment(cls, name: str, value: int = 1) -> None:
        cls._counters[name] = cls._counters.get(name, 0) + value

    @classmethod
    def gauge(cls, name: str, value: float) -> None:
        cls._counters[name] = value

    @classmethod
    def snapshot(cls) -> dict:
        return dict(cls._counters)
