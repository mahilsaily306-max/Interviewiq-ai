from app.api.middleware import jwt_required
from app.modules.report.models import Analytics
from flask import Blueprint, g, jsonify

analytics_api = Blueprint("analytics_api", __name__, url_prefix="/api")


@analytics_api.route("/analytics")
@jwt_required
def analytics():
    a = Analytics.query.filter_by(user_id=g.current_api_user.id).first()
    if not a:
        return jsonify({"total_interviews": 0, "completed_interviews": 0, "average_score": 0, "total_practice_time": 0})
    return jsonify(a.to_dict())
