from app.modules.report.service import ReportService
from flask import Blueprint, render_template
from flask_login import current_user, login_required

reports_bp = Blueprint("reports", __name__, url_prefix="/reports")
svc = ReportService()


@reports_bp.route("/")
@login_required
def list_reports():
    return render_template("reports/list.html", reports=svc.get_user_reports(current_user.id))


@reports_bp.route("/<int:report_id>")
@login_required
def view(report_id):
    try:
        return render_template("reports/view.html", report=svc.get_by_id(report_id, current_user.id))
    except ValueError:
        return render_template("errors/404.html"), 404
