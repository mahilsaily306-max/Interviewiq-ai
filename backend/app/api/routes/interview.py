from app.api.middleware import jwt_required
from app.modules.interview.service import InterviewService
from app.modules.report.service import ReportService
from flask import Blueprint, g, jsonify, request

interview_api = Blueprint("interview_api", __name__, url_prefix="/interviews/api")
svc = InterviewService()


@interview_api.route("/list")
@jwt_required
def list_interviews():
    return jsonify([i.to_dict() for i in svc.get_user_interviews(g.current_api_user.id)])


@interview_api.route("/<int:interview_id>")
@jwt_required
def detail(interview_id):
    try:
        return jsonify(svc.get_by_id(interview_id, g.current_api_user.id).to_dict())
    except ValueError as e:
        return jsonify({"error": str(e)}), 404


@interview_api.route("/<int:interview_id>/questions")
@jwt_required
def questions(interview_id):
    try:
        i = svc.get_by_id(interview_id, g.current_api_user.id)
        return jsonify([q.to_dict() for q in i.questions])
    except ValueError as e:
        return jsonify({"error": str(e)}), 404


create_api = Blueprint("create_api", __name__, url_prefix="/api/interviews")


@create_api.route("/create", methods=["POST"])
@jwt_required
def create():
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid request"}), 400
    try:
        i = svc.create(user_id=g.current_api_user.id, title=data["title"],
                       interview_type=data.get("type", "technical"),
                       role=data.get("role", ""), company=data.get("company", ""),
                       difficulty=data.get("difficulty", "medium"),
                       resume_id=data.get("resume_id"))
        return jsonify(i.to_dict()), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@create_api.route("/<int:interview_id>/answer", methods=["POST"])
@jwt_required
def submit_answer(interview_id):
    data = request.get_json()
    if not data:
        return jsonify({"error": "Invalid request"}), 400
    try:
        svc.submit_answer(data.get("question_id"), g.current_api_user.id,
                          data.get("answer_text", ""), data.get("time_taken", 0))
        return jsonify({"success": True}), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400


@create_api.route("/<int:interview_id>/report", methods=["POST"])
@jwt_required
def generate_report(interview_id):
    try:
        r = ReportService().generate(interview_id, g.current_api_user.id)
        return jsonify(r.to_dict()), 201
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
