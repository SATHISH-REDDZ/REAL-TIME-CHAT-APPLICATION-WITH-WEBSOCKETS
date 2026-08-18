from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from app.services.admin_service import AdminService
from app.models.user import User
from app.models.room import Room
from app.models.message import Message

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

def admin_required(f):
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash("Admin access required.", "danger")
            return redirect(url_for("chat.chat"))
        return f(*args, **kwargs)
    decorated.__name__ = f.__name__
    return decorated

@admin_bp.route("/")
@login_required
@admin_required
def dashboard():
    stats = AdminService.get_dashboard_stats()
    recent_users = User.query.order_by(User.created_at.desc()).limit(10).all()
    recent_messages = Message.query.order_by(Message.created_at.desc()).limit(10).all()
    return render_template(
        "admin/dashboard.html",
        stats=stats,
        recent_users=recent_users,
        recent_messages=recent_messages
    )

@admin_bp.route("/users")
@login_required
@admin_required
def users_list():
    users = User.query.all()
    return render_template("admin/users.html", users=users)

@admin_bp.route("/ban/<int:user_id>", methods=["POST"])
@login_required
@admin_required
def toggle_ban(user_id):
    user = User.query.get_or_404(user_id)
    new_ban_state = not user.is_banned
    AdminService.set_user_ban(current_user.id, user_id, new_ban_state)
    flash(f"User {user.username} ban status set to {new_ban_state}", "success")
    return redirect(url_for("admin.users_list"))
