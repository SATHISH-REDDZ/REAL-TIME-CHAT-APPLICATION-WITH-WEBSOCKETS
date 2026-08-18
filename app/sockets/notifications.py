from flask_login import current_user
from flask_socketio import emit

def register_notification_events(socketio):

    @socketio.on("send_notification")
    def handle_send_notification(data):
        target_user_id = data.get("user_id")
        title = data.get("title")
        content = data.get("content")

        emit("new_notification", {
            "title": title,
            "content": content,
            "sender": current_user.username if current_user.is_authenticated else "System"
        }, broadcast=True)
