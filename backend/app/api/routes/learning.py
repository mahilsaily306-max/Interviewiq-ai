from app.ai.prompt_manager import PromptManager
from app.api.middleware import jwt_required
from flask import Blueprint, jsonify, request

learning_api = Blueprint("learning_api", __name__, url_prefix="/api")


@learning_api.route("/learning-roadmap", methods=["POST"])
@jwt_required
def generate_roadmap():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid request"}), 400
    try:
        pm = PromptManager()
        roadmap = pm.generate_learning_roadmap(
            data.get("strengths", []), data.get("weaknesses", []),
            data.get("role", "Software Engineer"), data.get("days", 30),
        )
        return jsonify(roadmap)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
