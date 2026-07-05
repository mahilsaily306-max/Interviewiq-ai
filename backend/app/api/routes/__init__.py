from app.api.routes.analytics import analytics_api
from app.api.routes.auth import auth_api
from app.api.routes.health import health_api
from app.api.routes.interview import create_api, interview_api
from app.api.routes.learning import learning_api
from app.api.routes.notification import notification_api
from app.api.routes.report import report_api
from app.api.routes.resume import resume_api
from flask import Blueprint, render_template
from flask_login import current_user, login_required

main_bp = Blueprint("main", __name__)


@main_bp.route("/")
def index():
    return render_template("index.html")


@main_bp.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard/index.html")


def register_api_routes(app) -> None:
    from app.api.docs import register_docs
    register_docs(app)

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_api)
    app.register_blueprint(resume_api)
    app.register_blueprint(interview_api)
    app.register_blueprint(create_api)
    app.register_blueprint(report_api)
    app.register_blueprint(analytics_api)
    app.register_blueprint(learning_api)
    app.register_blueprint(notification_api)
    app.register_blueprint(health_api)
