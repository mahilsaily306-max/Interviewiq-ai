import logging
import sys

from flask import g
from pythonjsonlogger import jsonlogger

from flask import Flask


class RequestIdFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        try:
            record.request_id = getattr(g, "request_id", "-")
        except RuntimeError:
            record.request_id = "-"
        return True


class LoggingManager:
    @staticmethod
    def init_app(app: Flask) -> None:
        log_level = getattr(logging, app.config.get("LOG_LEVEL", "INFO").upper(), logging.INFO)

        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(log_level)

        fmt = jsonlogger.JsonFormatter(
            fmt="%(timestamp)s %(levelname)s %(name)s %(request_id)s %(message)s",
            timestamp=True,
            rename_fields={"levelname": "level", "name": "logger"},
        )
        handler.setFormatter(fmt)
        handler.addFilter(RequestIdFilter())

        app.logger.addHandler(handler)
        app.logger.setLevel(log_level)
        app.logger.info("Logging initialized at %s level", logging.getLevelName(log_level))
