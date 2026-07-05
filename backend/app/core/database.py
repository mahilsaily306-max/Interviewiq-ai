from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
migrate = Migrate()


def init_db(flask_app) -> None:
    import app.modules.auth.models  # noqa: F401
    import app.modules.resume.models  # noqa: F401
    import app.modules.interview.models  # noqa: F401
    import app.modules.report.models  # noqa: F401
    import app.modules.learning.models  # noqa: F401
    import app.modules.notification.models  # noqa: F401
    import app.modules.audit.models  # noqa: F401

    db.init_app(flask_app)
    migrate.init_app(flask_app, db)
    with flask_app.app_context():
        db.create_all()
