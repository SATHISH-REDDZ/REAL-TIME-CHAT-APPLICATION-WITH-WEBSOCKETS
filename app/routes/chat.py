from flask import Blueprint, render_template, redirect, url_for
from flask_login import current_user
from app.models.room import Room
from app.models.user import User

chat_bp = Blueprint("chat", __name__)

@chat_bp.route("/")
def home():
    if current_user.is_authenticated:
        return redirect(url_for("chat.chat"))
    return render_template("index.html")

@chat_bp.route("/chat")
def chat():
    username = current_user.username if current_user.is_authenticated else "Guest"
    rooms = Room.query.all()
    online_users = User.query.filter_by(is_online=True).all()
    all_users = User.query.all()
    return render_template(
        "chat.html",
        username=username,
        rooms=rooms,
        online_users=online_users,
        all_users=all_users,
        current_user=current_user
    )
