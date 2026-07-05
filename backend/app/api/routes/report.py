from app.api.middleware import jwt_required
from app.modules.report.pdf import generate_report_pdf
from app.modules.report.service import ReportService
from flask import Blueprint, g, jsonify, Response

report_api = Blueprint("report_api", __name__, url_prefix="/reports/api")
svc = ReportService()


@report_api.route("/list")
@jwt_required
def list_reports():
    return jsonify([r.to_dict() for r in svc.get_user_reports(g.current_api_user.id)])


@report_api.route("/<int:report_id>")
@jwt_required
def detail(report_id):
    try:
        return jsonify(svc.get_by_id(report_id, g.current_api_user.id).to_dict())
    except ValueError as e:
        return jsonify({"error": str(e)}), 404


@report_api.route("/<int:rid>/pdf")
@jwt_required
def download_report_pdf(rid):
    report = svc.get_by_id(rid, g.current_api_user.id)
    pdf_bytes = generate_report_pdf(report)
    return Response(pdf_bytes, mimetype="application/pdf",
                    headers={"Content-Disposition": f"attachment;filename=report_{rid}.pdf"})
