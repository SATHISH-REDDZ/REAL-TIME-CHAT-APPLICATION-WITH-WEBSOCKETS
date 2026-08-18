from flask import Blueprint, jsonify, request
from flask_login import current_user, login_required
from app.models.room import Room
from app.models.user import User
from app.models.message import Message
from app.services.chat_service import ChatService
from app.services.user_service import UserService

api_bp = Blueprint("api", __name__, url_prefix="/api")

@api_bp.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "success",
        "application": "Real-Time Chat Application",
        "websocket": "enabled"
    })

@api_bp.route("/ready", methods=["GET"])
def ready():
    from app.extensions import db
    try:
        db.session.execute(db.select(1))
        db_status = "connected"
    except Exception as e:
        db_status = f"disconnected ({str(e)})"

    return jsonify({
        "status": "healthy" if db_status == "connected" else "unhealthy",
        "database": db_status,
        "websocket": "ready"
    })

@api_bp.route("/rooms", methods=["GET"])
def get_rooms():
    rooms = Room.query.all()
    return jsonify([r.to_dict() for r in rooms])

@api_bp.route("/rooms", methods=["POST"])

def create_room():
    data = request.get_json() or {}
    name = data.get("name", "").strip()
    description = data.get("description", "").strip()
    is_private = data.get("is_private", False)

    if not name:
        return jsonify({"error": "Room name is required"}), 400

    existing = Room.query.filter_by(name=name).first()
    if existing:
        return jsonify({"error": "Room already exists"}), 400

    created_by = current_user.id if current_user.is_authenticated else None
    room = ChatService.get_or_create_room(name, description, is_private, created_by)
    return jsonify(room.to_dict()), 201

@api_bp.route("/rooms/<identifier>/messages", methods=["GET"])
def get_messages(identifier):
    if identifier.isdigit():
        room = db.session.get(Room, int(identifier))
    else:
        room = Room.query.filter_by(name=identifier).first()

    if not room:
        return jsonify({"error": "Room not found"}), 404

    limit = request.args.get("limit", 50, type=int)
    messages = ChatService.get_room_messages(room.id, limit)
    return jsonify([m.to_dict() for m in messages])

@api_bp.route("/rooms/<identifier>/messages", methods=["POST"])
def post_message(identifier):
    if identifier.isdigit():
        room = db.session.get(Room, int(identifier))
    else:
        room = Room.query.filter_by(name=identifier).first()

    if not room:
        return jsonify({"error": "Room not found"}), 404

    data = request.get_json() or {}
    content = data.get("content", "").strip()

    if not content:
        return jsonify({"error": "Message content cannot be empty"}), 400

    sender_id = current_user.id if current_user.is_authenticated else 1
    msg = ChatService.save_message(sender_id, room.id, content)
    return jsonify(msg.to_dict()), 201

@api_bp.route("/users", methods=["GET"])
def get_users():
    search_q = request.args.get("q", "").strip()
    if search_q:
        users = UserService.search_users(search_q)
    else:
        users = User.query.all()
    return jsonify([u.to_dict() for u in users])

@api_bp.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify(user.to_dict())

@api_bp.route("/messages/<int:message_id>", methods=["DELETE"])
@login_required
def delete_message(message_id):
    success = ChatService.delete_message(message_id, current_user.id)
    if success:
        return jsonify({"status": "deleted", "message_id": message_id})
    return jsonify({"error": "Unauthorized or message not found"}), 403

# Global Search API
@api_bp.route("/search", methods=["GET"])
def global_search():
    q = request.args.get("q", "").strip()
    if not q:
        return jsonify({"users": [], "rooms": [], "messages": []})

    from app.repositories.user_repository import UserRepository
    from app.repositories.room_repository import RoomRepository
    from app.repositories.message_repository import MessageRepository

    users = UserRepository.search(q)
    rooms = RoomRepository.search(q)
    messages = MessageRepository.search(q)

    return jsonify({
        "users": [u.to_dict() for u in users],
        "rooms": [r.to_dict() for r in rooms],
        "messages": [m.to_dict() for m in messages]
    })

# Direct Conversations API
@api_bp.route("/conversations", methods=["GET"])
@login_required
def get_conversations():
    from app.services.dm_service import DMService
    convs = DMService.get_user_conversations(current_user.id)
    return jsonify([c.to_dict() for c in convs])

@api_bp.route("/conversations/<int:target_user_id>", methods=["POST"])
@login_required
def start_conversation(target_user_id):
    from app.services.dm_service import DMService
    conv = DMService.get_or_create_conversation(current_user.id, target_user_id)
    if conv:
        return jsonify(conv.to_dict()), 201
    return jsonify({"error": "Cannot create conversation"}), 400

# Notifications API
@api_bp.route("/notifications", methods=["GET"])
@login_required
def get_notifications():
    from app.services.notification_service import NotificationService
    notifs = NotificationService.get_user_notifications(current_user.id)
    return jsonify([n.to_dict() for n in notifs])

# AI Assistant REST API
@api_bp.route("/ai/ask", methods=["POST"])
def ai_ask():
    data = request.get_json() or {}
    prompt = data.get("prompt", "").strip()
    if not prompt:
        return jsonify({"error": "Prompt required"}), 400

    from app.services.ai_service import AIService
    reply = AIService.generate_response(prompt)
    return jsonify({"prompt": prompt, "response": reply})
