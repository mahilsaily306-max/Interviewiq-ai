from app.modules.interview.service import InterviewService
from app.modules.report.service import ReportService
from flask import Blueprint, jsonify, redirect, render_template, request, url_for
from flask_login import current_user, login_required

interviews_bp = Blueprint("interviews", __name__, url_prefix="/interviews")
svc = InterviewService()


@interviews_bp.route("/")
@login_required
def list_interviews():
    return render_template("interviews/list.html", interviews=svc.get_user_interviews(current_user.id))


@interviews_bp.route("/new", methods=["GET", "POST"])
@login_required
def new_interview():
    from app.modules.resume.models import Resume
    resumes = Resume.query.filter_by(user_id=current_user.id, deleted_at=None).all()
    if request.method == "POST":
        try:
            i = svc.create(user_id=current_user.id, title=request.form["title"],
                           interview_type=request.form.get("type", "technical"),
                           role=request.form.get("role", ""), company=request.form.get("company", ""),
                           difficulty=request.form.get("difficulty", "medium"),
                           resume_id=request.form.get("resume_id", type=int))
            return redirect(url_for("interviews.session", interview_id=i.id))
        except ValueError as e:
            return render_template("interviews/new.html", resumes=resumes, error=str(e))
    return render_template("interviews/new.html", resumes=resumes)


@interviews_bp.route("/<int:interview_id>")
@login_required
def session(interview_id):
    try:
        return render_template("interviews/session.html", interview=svc.get_by_id(interview_id, current_user.id))
    except ValueError:
        return render_template("errors/404.html"), 404


@interviews_bp.route("/<int:interview_id>/submit", methods=["POST"])
@login_required
def submit_answer(interview_id):
    try:
        interview = svc.get_by_id(interview_id, current_user.id)
        svc.submit_answer(request.form.get("question_id", type=int), current_user.id,
                          request.form.get("answer_text", ""), request.form.get("time_taken", type=int, default=0))
        if interview.status == "completed":
            ReportService().generate(interview_id, current_user.id)
            return redirect(url_for("reports.view", report_id=interview.id))
        return redirect(url_for("interviews.session", interview_id=interview.id))
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
