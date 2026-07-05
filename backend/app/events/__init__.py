import logging

logger = logging.getLogger(__name__)

_listeners = {}


def dispatch(event: str, **data) -> None:
    if event in _listeners:
        for listener in _listeners[event]:
            try:
                listener(**data)
            except Exception as e:
                logger.exception("Event handler %s failed: %s", listener.__name__, e)


def on(event: str):
    def decorator(fn):
        _listeners.setdefault(event, []).append(fn)
        return fn
    return decorator
