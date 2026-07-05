from functools import wraps

from flask import abort, g
from flask_login import current_user


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            abort(403)
        return f(*args, **kwargs)
    return decorated


def api_admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        user = getattr(g, "current_api_user", None)
        if not user or not user.is_admin:
            return {"error": "Forbidden"}, 403
        return f(*args, **kwargs)
    return decorated


def owner_or_admin(resource_attr="user_id"):
    def decorator(f):
        @wraps(f)
        def decorated(*args, **kwargs):
            from flask import request
            user = getattr(g, "current_api_user", current_user)
            resource_id = kwargs.get(resource_attr) or request.view_args.get(resource_attr)
            if not user.is_admin and user.id != resource_id:
                abort(403)
            return f(*args, **kwargs)
        return decorated
    return decorator
