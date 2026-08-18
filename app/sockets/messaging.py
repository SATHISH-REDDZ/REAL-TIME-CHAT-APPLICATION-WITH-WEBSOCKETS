from datetime import datetime, timezone
from flask import request
from flask_login import current_user
from flask_socketio import emit
from app.services.chat_service import ChatService
from app.models.room import Room
from app.models.user import User

def register_message_events(socketio):

    @socketio.on("send_message")
    def handle_message(data):
        room_name = data.get("room")
        content = data.get("message") or data.get("content")
        username = data.get("username")

        if current_user.is_authenticated:
            username = current_user.username
            sender_id = current_user.id
        else:
            username = username or "Guest"
            sender_id = None

        if not content or not room_name:
            return

        room = Room.query.filter_by(name=room_name).first()
        saved_msg = None
        if room and sender_id:
            saved_msg = ChatService.save_message(sender_id, room.id, content)

        msg_id = saved_msg.id if saved_msg else None
        created_at = saved_msg.created_at.strftime("%I:%M %p") if saved_msg else datetime.now(timezone.utc).strftime("%I:%M %p")

        message_data = {
            "id": msg_id,
            "username": username,
            "sender_id": sender_id,
            "message": content,
            "room": room_name,
            "timestamp": created_at,
            "is_edited": False
        }

        emit("receive_message", message_data, room=room_name)

        # AI Assistant Trigger
        if content.lower().startswith("@ai") or content.lower().startswith("ai:"):
            from app.services.ai_service import AIService
            ai_query = content[3:].strip() or content
            ai_reply = AIService.generate_response(ai_query)
            
            ai_msg_data = {
                "id": None,
                "username": "AI Assistant 🤖",
                "sender_id": 999,
                "message": ai_reply,
                "room": room_name,
                "timestamp": datetime.now(timezone.utc).strftime("%I:%M %p"),
                "is_edited": False
            }
            emit("receive_message", ai_msg_data, room=room_name)
        elif username not in ["AI Assistant 🤖", "System"]:
            import random
            # Select random online user to reply
            other_online = User.query.filter(User.status == 'online', User.username != username).all()
            if other_online:
                responder = random.choice(other_online)
                resp_name = getattr(responder, 'display_name', None) or responder.username

                prompt_low = content.lower()
                if any(w in prompt_low for w in ["hi", "hello", "hey"]):
                    replies = [
                        f"Hey @{username}! Glad to see you active in #{room_name}.",
                        f"Hello {username}! Hope you are having a great time testing WebSockets!",
                        f"Hi @{username}! Welcome to the group."
                    ]
                elif "?" in prompt_low or any(w in prompt_low for w in ["how", "what", "why", "where"]):
                    replies = [
                        f"That's a great question @{username}! Real-time WebSockets handle this with instant broadcasting.",
                        f"Interesting thought @{username}. Everything in #{room_name} updates with zero latency!",
                        f"Good query @{username}! Check out our repository architecture for details."
                    ]
                else:
                    replies = [
                        f"Great point @{username}! The real-time messaging here is super smooth.",
                        f"Totally agree @{username}! Loving the live atmosphere in #{room_name}.",
                        f"Awesome update @{username}! Let's keep the discussion going."
                    ]

                reply_text = random.choice(replies)
                saved_reply = ChatService.save_message(responder.id, room.id, reply_text) if room else None

                reply_msg_data = {
                    "id": saved_reply.id if saved_reply else None,
                    "username": resp_name,
                    "sender_id": responder.id,
                    "message": reply_text,
                    "room": room_name,
                    "timestamp": datetime.now(timezone.utc).strftime("%I:%M %p"),
                    "is_edited": False
                }
                emit("receive_message", reply_msg_data, room=room_name)

    @socketio.on("edit_message")
    def handle_edit(data):
        if not current_user.is_authenticated:
            return
        message_id = data.get("message_id")
        new_content = data.get("new_content")
        room_name = data.get("room")

        updated_msg = ChatService.edit_message(message_id, current_user.id, new_content)
        if updated_msg:
            emit("message_edited", {
                "message_id": message_id,
                "new_content": new_content,
                "room": room_name
            }, room=room_name)

    @socketio.on("delete_message")
    def handle_delete(data):
        if not current_user.is_authenticated:
            return
        message_id = data.get("message_id")
        room_name = data.get("room")

        success = ChatService.delete_message(message_id, current_user.id)
        if success:
            emit("message_deleted", {
                "message_id": message_id,
                "room": room_name
            }, room=room_name)

    @socketio.on("mark_read")
    def handle_mark_read(data):
        if not current_user.is_authenticated:
            return
        message_id = data.get("message_id")
        room_name = data.get("room")

        if message_id:
            ChatService.mark_message_as_read(message_id, current_user.id)
            emit("message_read_receipt", {
                "message_id": message_id,
                "user_id": current_user.id,
                "username": current_user.username,
                "room": room_name
            }, room=room_name)
