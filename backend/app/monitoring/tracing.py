import logging

logger = logging.getLogger(__name__)


class Tracer:
    @staticmethod
    def trace(name: str, **tags) -> None:
        logger.debug("Trace: %s %s", name, tags)
