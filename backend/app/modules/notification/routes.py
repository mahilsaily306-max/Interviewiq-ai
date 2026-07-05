from app.api.middleware.auth import jwt_required
from app.modules.notification.service import NotificationService
from flask import Blueprint, g, jsonify

notification_bp = Blueprint("notification", __name__, url_prefix="/notifications")
svc = NotificationService()


@notification_bp.route("/api/list")
@jwt_required
def api_list():
    return jsonify(svc.get_notifications(g.current_api_user.id))


@notification_bp.route("/api/unread")
@jwt_required
def api_unread():
    return jsonify({"count": svc.get_unread_count(g.current_api_user.id)})


@notification_bp.route("/api/<int:nid>/read", methods=["POST"])
@jwt_required
def api_mark_read(nid):
    svc.mark_read(nid, g.current_api_user.id)
    return jsonify({"success": True})


@notification_bp.route("/api/read-all", methods=["POST"])
@jwt_required
def api_mark_all_read():
    svc.mark_all_read(g.current_api_user.id)
    return jsonify({"success": True})
