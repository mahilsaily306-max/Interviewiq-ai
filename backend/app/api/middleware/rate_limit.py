import time
from functools import wraps

from flask import current_app, jsonify, request

_requests: dict[str, list[float]] = {}


def _get_redis():
    """Get Redis client from CacheManager if available."""
    from app.core.cache import CacheManager
    return CacheManager._client


def rate_limit(limit: int | None = None, window: int | None = None):
    def decorator(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            if current_app.config.get("TESTING", False):
                return f(*args, **kwargs)
            actual_limit = limit or current_app.config.get("RATE_LIMIT_DEFAULT", 200)
            actual_window = window or current_app.config.get("RATE_LIMIT_WINDOW", 3600)
            key = f"rate_limit:{request.remote_addr}:{request.endpoint}"
            now = time.time()

            redis_client = _get_redis()
            if redis_client:
                pipe = redis_client.pipeline()
                pipe.incr(key)
                pipe.expire(key, int(actual_window))
                count, _ = pipe.execute()
                if count > actual_limit:
                    return jsonify({"error": "Rate limit exceeded"}), 429
                return f(*args, **kwargs)

            # Fallback: in-memory
            window_start = now - actual_window
            if key in _requests:
                _requests[key] = [t for t in _requests[key] if t > window_start]
            if key not in _requests:
                _requests[key] = []
            if len(_requests[key]) >= actual_limit:
                return jsonify({"error": "Rate limit exceeded"}), 429
            _requests.setdefault(key, []).append(now)
            return f(*args, **kwargs)
        return decorated
    return decorator
