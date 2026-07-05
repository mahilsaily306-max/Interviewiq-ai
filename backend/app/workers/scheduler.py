import logging

logger = logging.getLogger(__name__)


class Scheduler:
    @staticmethod
    def setup(app) -> None:
        logger.info("Scheduler initialized (stub)")
