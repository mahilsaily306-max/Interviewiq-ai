from app.modules.resume.service import ResumeService
from flask import Blueprint, redirect, render_template, request, url_for
from flask_login import current_user, login_required

resume_bp = Blueprint("resume", __name__, url_prefix="/resume")
svc = ResumeService()


@resume_bp.route("/", methods=["GET", "POST"])
@login_required
def upload():
    if request.method == "POST":
        if "file" not in request.files:
            return render_template("resume/upload.html", error="No file selected")
        try:
            from flask import current_app
            svc.upload(current_user.id, request.files["file"], current_app.config["UPLOAD_FOLDER"])
            return redirect(url_for("resume.list_resumes"))
        except ValueError as e:
            return render_template("resume/upload.html", error=str(e))
    return render_template("resume/upload.html")


@resume_bp.route("/list")
@login_required
def list_resumes():
    return render_template("resume/list.html", resumes=svc.get_user_resumes(current_user.id))


@resume_bp.route("/<int:resume_id>")
@login_required
def detail(resume_id):
    try:
        return render_template("resume/detail.html", resume=svc.get_by_id(resume_id, current_user.id))
    except ValueError:
        return render_template("errors/404.html"), 404


@resume_bp.route("/<int:resume_id>/delete", methods=["POST"])
@login_required
def delete(resume_id):
    try:
        svc.delete(resume_id, current_user.id)
        return redirect(url_for("resume.list_resumes"))
    except ValueError:
        return render_template("errors/404.html"), 404
