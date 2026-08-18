from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app.services.message_service import MessageService
from app.repositories.message_repository import MessageRepository
from app.utils.decorators import room_access_required

message_bp = Blueprint('message_routes', __name__)

@message_bp.route('/api/messages/<int:room_id>', methods=['GET'])
@login_required
@room_access_required
def api_get_room_messages(room_id):
    before_id = request.args.get('before_id', type=int)
    limit = request.args.get('limit', default=50, type=int)
    success, msg, messages = MessageService.get_room_messages(room_id, current_user.id, limit=limit, before_id=before_id)
    if not success:
        return jsonify({'error': msg, 'status': 403}), 403
    return jsonify(messages), 200

@message_bp.route('/api/messages', methods=['POST'])
@login_required
def api_send_message():
    data = request.get_json() or {}
    room_id = data.get('room_id')
    recipient_id = data.get('recipient_id')
    content = data.get('content')

    if room_id:
        success, msg, message_data = MessageService.send_room_message(current_user.id, room_id, content)
    elif recipient_id:
        success, msg, message_data = MessageService.send_direct_message(current_user.id, recipient_id, content)
    else:
        return jsonify({'error': 'Target room_id or recipient_id must be provided.', 'status': 400}), 400

    if success:
        return jsonify(message_data), 201
    return jsonify({'error': msg, 'status': 400}), 400

@message_bp.route('/api/conversations', methods=['GET'])
@login_required
def api_get_conversations():
    conversations = MessageRepository.get_user_conversations(current_user.id)
    result = [c.to_dict(current_user_id=current_user.id) for c in conversations]
    return jsonify(result), 200

@message_bp.route('/api/conversations', methods=['POST'])
@login_required
def api_create_conversation():
    data = request.get_json() or {}
    recipient_id = data.get('recipient_id')
    if not recipient_id:
        return jsonify({'error': 'recipient_id is required.', 'status': 400}), 400

    conv = MessageRepository.get_or_create_conversation(current_user.id, recipient_id)
    return jsonify(conv.to_dict(current_user_id=current_user.id)), 201

@message_bp.route('/api/conversations/<int:other_user_id>/messages', methods=['GET'])
@login_required
def api_get_direct_messages(other_user_id):
    before_id = request.args.get('before_id', type=int)
    limit = request.args.get('limit', default=50, type=int)
    success, msg, conv_id, messages = MessageService.get_conversation_messages(current_user.id, other_user_id, limit=limit, before_id=before_id)
    return jsonify({'conversation_id': conv_id, 'messages': messages}), 200
