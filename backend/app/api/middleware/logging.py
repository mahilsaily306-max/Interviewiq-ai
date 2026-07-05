import logging
import time

from flask import g, request

logger = logging.getLogger("api.request")


def request_logger(response):
    if hasattr(g, "request_id"):
        elapsed = time.time() - g.get("start_time", time.time())
        logger.info(
            "%s %s -> %s (%.3fs)",
            request.method,
            request.path,
            response.status_code,
            elapsed,
        )
    return response
