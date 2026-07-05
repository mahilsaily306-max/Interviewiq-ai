from flask import Blueprint, g, jsonify, request

from app.api.middleware.auth import jwt_required
from app.api.middleware.rate_limit import rate_limit
from app.modules.auth.service import AuthService

auth_api = Blueprint("auth_api", __name__, url_prefix="/auth/api")
svc = AuthService()


@auth_api.route("/login", methods=["POST"])
@rate_limit(limit=10, window=60)
def login():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid request"}), 400
    try:
        return jsonify(svc.login(data["email"], data["password"])), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 401


@auth_api.route("/register", methods=["POST"])
@rate_limit(limit=5, window=3600)
def register():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid request"}), 400
    try:
        return jsonify(svc.register(data["email"], data["username"], data["password"], data.get("full_name", ""))), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@auth_api.route("/me", methods=["GET"])
@jwt_required
def me():
    return jsonify(g.current_api_user.to_dict())
