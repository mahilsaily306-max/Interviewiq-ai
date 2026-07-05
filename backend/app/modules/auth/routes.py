from app.modules.auth.models import User
from app.modules.auth.service import AuthService
from flask import Blueprint, redirect, render_template, request, url_for
from flask_login import current_user, login_required, login_user, logout_user

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")
svc = AuthService()


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    if request.method == "POST":
        try:
            result = svc.login(request.form["email"], request.form["password"])
            user = User.query.get(result["user"]["id"])
            login_user(user)
            return redirect(request.args.get("next", url_for("main.dashboard")))
        except ValueError as e:
            return render_template("auth/login.html", error=str(e))
    return render_template("auth/login.html")


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    if request.method == "POST":
        try:
            svc.register(request.form["email"], request.form["username"], request.form["password"], request.form.get("full_name", ""))
            return redirect(url_for("auth.login"))
        except ValueError as e:
            return render_template("auth/register.html", error=str(e))
    return render_template("auth/register.html")


@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("main.index"))


@auth_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    if request.method == "POST":
        try:
            svc.update_profile(current_user.id, full_name=request.form.get("full_name"), bio=request.form.get("bio"))
            return redirect(url_for("auth.profile"))
        except ValueError as e:
            return render_template("auth/profile.html", error=str(e))
    return render_template("auth/profile.html")
