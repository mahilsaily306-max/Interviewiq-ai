from app.api.middleware import jwt_required
from flask import Blueprint, jsonify

notification_api = Blueprint("notification_api", __name__, url_prefix="/api/notifications")


@notification_api.route("/")
@jwt_required
def list_notifications():
    return jsonify([])
