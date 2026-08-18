from flask_login import current_user
from flask_socketio import join_room, leave_room, emit
from app.services.chat_service import ChatService

def register_room_events(socketio):

    @socketio.on("join_room")
    def handle_join(data):
        username = data.get("username")
        room_name = data.get("room") or data.get("room_name")

        if current_user.is_authenticated:
            username = current_user.username

        if not room_name:
            return

        join_room(room_name)

        # Ensure room exists in DB
        room = ChatService.get_or_create_room(room_name)
        if current_user.is_authenticated and room:
            ChatService.add_user_to_room(current_user.id, room.id)

        emit("room_notification", {
            "message": f"{username} joined the room.",
            "username": username,
            "room": room_name,
            "type": "join"
        }, room=room_name)

    @socketio.on("leave_room")
    def handle_leave(data):
        username = data.get("username")
        room_name = data.get("room") or data.get("room_name")

        if current_user.is_authenticated:
            username = current_user.username

        if not room_name:
            return

        leave_room(room_name)

        emit("room_notification", {
            "message": f"{username} left the room.",
            "username": username,
            "room": room_name,
            "type": "leave"
        }, room=room_name)
