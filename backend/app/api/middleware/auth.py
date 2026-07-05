from functools import wraps

from flask import abort, g, jsonify, request
from flask_login import current_user


def jwt_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):

        from app.core.security import SecurityManager

        auth = request.headers.get("Authorization", "")
        if not auth.startswith("Bearer "):
            return jsonify({"error": "Authentication required"}), 401
        token = auth.split(" ", 1)[1]
        payload = SecurityManager.decode_jwt(token)
        if not payload:
            return jsonify({"error": "Invalid or expired token"}), 401
        from app.core.database import db
        from app.modules.auth.models import User

        user = db.session.get(User, int(payload["sub"]))
        if not user or not user.is_active:
            return jsonify({"error": "User not found"}), 401
        g.current_api_user = user
        return f(*args, **kwargs)
    return decorated


def login_required_api(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated:
            return jsonify({"error": "Authentication required"}), 401
        return f(*args, **kwargs)
    return decorated


def admin_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            abort(403)
        return f(*args, **kwargs)
    return decorated
