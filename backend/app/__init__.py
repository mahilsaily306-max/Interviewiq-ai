import json

import sentry_sdk
from flask import Flask
from sentry_sdk.integrations.flask import FlaskIntegration
from flask_cors import CORS
from flask_login import LoginManager
from flask_talisman import Talisman
from flask_wtf.csrf import CSRFProtect

from app.api.middleware.request_id import RequestIDMiddleware
from app.core.cache import CacheManager
from app.core.config import config
from app.core.database import db, init_db as _init_db
from app.core.logging import LoggingManager
from app.modules.auth.models import User

login_manager = LoginManager()
csrf = CSRFProtect()
talisman = Talisman()


def create_app(config_name: str = "default") -> Flask:
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    if app.config.get("SENTRY_DSN"):
        sentry_sdk.init(
            dsn=app.config["SENTRY_DSN"],
            integrations=[FlaskIntegration()],
            traces_sample_rate=0.1,
            environment=app.config.get("FLASK_ENV", "development"),
        )

    _init_db(app)
    login_manager.init_app(app)
    csrf.init_app(app)
    CORS(app)
    talisman.init_app(
        app,
        force_https=not app.config.get("TESTING", False),
        strict_transport_security=not app.config.get("TESTING", False),
        content_security_policy=None,
    )

    login_manager.login_view = "auth.login"
    login_manager.login_message_category = "info"

    @login_manager.user_loader
    def load_user(user_id: str) -> User | None:
        return db.session.get(User, int(user_id))

    RequestIDMiddleware(app)
    LoggingManager.init_app(app)
    CacheManager.init_app(app)

    from app.infrastructure.search import SearchEngine
    SearchEngine.init_app(app)

    from app.api.routes import register_api_routes
    from app.modules.auth.routes import auth_bp
    from app.modules.interview.routes import interviews_bp
    from app.modules.learning.routes import learning_bp
    from app.modules.notification.routes import notification_bp
    from app.modules.report.routes import reports_bp
    from app.modules.resume.routes import resume_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(resume_bp)
    app.register_blueprint(interviews_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(learning_bp)
    app.register_blueprint(notification_bp)
    register_api_routes(app)

    from app.core.error_handler import register_error_handlers
    register_error_handlers(app)

    from app.core.context_processors import inject_globals
    app.context_processor(inject_globals)

    @app.template_filter("from_json")
    def from_json_filter(value):
        if isinstance(value, str):
            try:
                return json.loads(value)
            except (json.JSONDecodeError, TypeError):
                return []
        return value or []

    @app.after_request
    def log_request(response):
        from app.api.middleware.logging import request_logger
        return request_logger(response)

    from app.cli import register_commands
    register_commands(app)

    return app
