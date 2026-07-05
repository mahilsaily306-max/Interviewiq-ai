from app.api.middleware import jwt_required
from app.modules.resume.service import ResumeService
from flask import Blueprint, current_app, g, jsonify, request

resume_api = Blueprint("resume_api", __name__, url_prefix="/resume/api")
svc = ResumeService()


@resume_api.route("/upload", methods=["POST"])
@jwt_required
def upload():
    if "file" not in request.files:
        return jsonify({"error": "No file"}), 400
    try:
        r = svc.upload(g.current_api_user.id, request.files["file"], current_app.config["UPLOAD_FOLDER"])
        return jsonify(r.to_dict()), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@resume_api.route("/list")
@jwt_required
def list_resumes():
    return jsonify([r.to_dict() for r in svc.get_user_resumes(g.current_api_user.id)])
