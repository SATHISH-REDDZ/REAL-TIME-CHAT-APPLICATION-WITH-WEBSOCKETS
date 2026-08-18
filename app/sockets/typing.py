from flask_login import current_user
from flask_socketio import emit

def register_typing_events(socketio):

    @socketio.on("typing")
    def handle_typing(data):
        room = data.get("room")
        username = data.get("username")

        if current_user.is_authenticated:
            username = current_user.username

        emit("user_typing", {
            "username": username,
            "room": room
        }, room=room, include_self=False)

    @socketio.on("stop_typing")
    def handle_stop_typing(data):
        room = data.get("room")
        username = data.get("username")

        if current_user.is_authenticated:
            username = current_user.username

        emit("user_stopped_typing", {
            "username": username,
            "room": room
        }, room=room, include_self=False)
