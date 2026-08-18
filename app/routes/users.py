from flask import Blueprint, render_template, request, flash, redirect, url_for
from flask_login import login_required, current_user
from app.services.user_service import UserService

users_bp = Blueprint("users", __name__, url_prefix="/users")

@users_bp.route("/profile", methods=["GET", "POST"])
@login_required
def profile():
    if request.method == "POST":
        username = request.form.get("username", "").strip()
        email = request.form.get("email", "").strip()

        success, result = UserService.update_profile(current_user.id, username, email)
        if success:
            flash("Profile updated successfully!", "success")
            return redirect(url_for("users.profile"))
        else:
            flash(result, "danger")

    return render_template("profile.html", user=current_user)
