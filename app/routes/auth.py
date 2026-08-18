from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from app.services.auth_service import AuthService
from app.services.user_service import UserService

auth_bp = Blueprint("auth", __name__, url_prefix="/auth")

@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if current_user.is_authenticated:
        return redirect(url_for("chat.chat"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()
        password = request.form.get("password", "").strip()

        if not username or not email or not password:
            flash("All fields are required.", "danger")
            return render_template("register.html")

        success, result = AuthService.register_user(username, email, password)
        if success:
            flash("Account created successfully! Please log in.", "success")
            return redirect(url_for("auth.login"))
        else:
            flash(result, "danger")

    return render_template("register.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if current_user.is_authenticated:
        return redirect(url_for("chat.chat"))

    if request.method == "POST":
        username_or_email = request.form.get("username", "").strip()
        password = request.form.get("password", "").strip()

        if not username_or_email or not password:
            flash("Please enter both username/email and password.", "danger")
            return render_template("login.html")

        success, result = AuthService.authenticate_user(username_or_email, password)
        if success:
            login_user(result)
            UserService.set_online_status(result.id, True)
            flash(f"Welcome back, {result.username}!", "success")
            return redirect(url_for("chat.chat"))
        else:
            flash(result, "danger")

    return render_template("login.html")

@auth_bp.route("/logout")
@login_required
def logout():
    UserService.set_online_status(current_user.id, False)
    logout_user()
    flash("You have been logged out.", "info")
    return redirect(url_for("auth.login"))
