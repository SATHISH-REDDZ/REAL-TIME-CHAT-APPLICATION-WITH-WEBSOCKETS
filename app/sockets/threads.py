from datetime import datetime
from flask_login import current_user
from flask_socketio import emit
from app.services.chat_service import ChatService

def register_thread_events(socketio):

    @socketio.on("reply_message")
    def handle_reply(data):
        room_name = data.get("room")
        content = data.get("message") or data.get("content")
        reply_to_id = data.get("reply_to_id")
        username = current_user.username if current_user.is_authenticated else "Guest"
        sender_id = current_user.id if current_user.is_authenticated else None

        if not content or not room_name or not reply_to_id:
            return

        room = ChatService.get_or_create_room(room_name)
        saved_msg = ChatService.save_message(sender_id, room.id, content)
        saved_msg.reply_to_id = reply_to_id
        from app.extensions import db
        db.session.commit()

        emit("receive_message", saved_msg.to_dict(), room=room_name)
