from app.modules.learning.service import LearningService
from flask import Blueprint, render_template
from flask_login import current_user, login_required

learning_bp = Blueprint("learning", __name__, url_prefix="/learning")
svc = LearningService()


@learning_bp.route("/")
@login_required
def dashboard():
    return render_template("learning/dashboard.html", paths=svc.get_user_paths(current_user.id))


@learning_bp.route("/active")
@login_required
def active():
    path = svc.get_active(current_user.id)
    if not path:
        return render_template("learning/empty.html")
    return render_template("learning/path.html", path=path)
