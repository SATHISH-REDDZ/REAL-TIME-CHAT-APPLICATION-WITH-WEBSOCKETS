from flask import request
from flask_login import current_user
from flask_socketio import emit
from app.services.user_service import UserService

def register_connection_events(socketio):

    @socketio.on("connect")
    def handle_connect():
        user_info = "Guest"
        if current_user.is_authenticated:
            user_info = current_user.username
            UserService.set_online_status(current_user.id, True)
            emit("user_online", {
                "user_id": current_user.id,
                "username": current_user.username
            }, broadcast=True)

        print(f"Client connected [{request.sid}]: {user_info}")
        emit("connection_status", {
            "status": "connected",
            "message": "Connected successfully to Chat Server",
            "sid": request.sid,
            "username": user_info
        })

    @socketio.on("disconnect")
    def handle_disconnect():
        if current_user.is_authenticated:
            UserService.set_online_status(current_user.id, False)
            emit("user_offline", {
                "user_id": current_user.id,
                "username": current_user.username
            }, broadcast=True)

        print(f"Client disconnected [{request.sid}]")
