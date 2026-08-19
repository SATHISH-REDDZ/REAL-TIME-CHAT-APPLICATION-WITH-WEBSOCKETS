from flask import request
from flask_login import current_user
from flask_socketio import join_room as socket_join_room, leave_room as socket_leave_room, emit
from app.extensions import socketio
from app.services.presence_service import PresenceService
from app.services.room_service import RoomService
from app.services.message_service import MessageService
from app.services.notification_service import NotificationService
from app.websocket.presence import register_connection, remove_connection

def handle_connect():
    if not current_user.is_authenticated:
        return False
    register_connection(request.sid, current_user.id)
    # Join user's personal room for direct messages and personal notifications
    socket_join_room(f"user_{current_user.id}")
    
    # Broadcast presence update
    emit('user_presence_change', {
        'user_id': current_user.id,
        'username': current_user.username,
        'status': 'online'
    }, broadcast=True)

def handle_disconnect():
    if current_user.is_authenticated:
        user_id = current_user.id
        remove_connection(request.sid)
        emit('user_presence_change', {
            'user_id': user_id,
            'username': current_user.username,
            'status': 'offline'
        }, broadcast=True)

def handle_join_room(data):
    if not current_user.is_authenticated:
        return
    room_id = data.get('room_id')
    if not room_id:
        return

    # Check access
    success, msg = RoomService.join_room(room_id, current_user.id)
    if success:
        room_name = f"room_{room_id}"
        socket_join_room(room_name)
        emit('user_joined_room', {
            'room_id': room_id,
            'user_id': current_user.id,
            'username': current_user.username
        }, to=room_name)

def handle_leave_room(data):
    if not current_user.is_authenticated:
        return
    room_id = data.get('room_id')
    if not room_id:
        return
    room_name = f"room_{room_id}"
    socket_leave_room(room_name)
    emit('user_left_room', {
        'room_id': room_id,
        'user_id': current_user.id,
        'username': current_user.username
    }, to=room_name)

def handle_send_message(data):
    if not current_user.is_authenticated:
        return
    room_id = data.get('room_id')
    content = data.get('content')
    if not room_id or not content:
        return

    success, msg, msg_data = MessageService.send_room_message(current_user.id, room_id, content)
    if success:
        room_name = f"room_{room_id}"
        emit('new_message', msg_data, to=room_name)

def handle_send_dm(data):
    if not current_user.is_authenticated:
        return
    recipient_id = data.get('recipient_id')
    content = data.get('content')
    if not recipient_id or not content:
        return

    success, msg, msg_data = MessageService.send_direct_message(current_user.id, recipient_id, content)
    if success:
        # Emit to sender and recipient personal rooms
        emit('new_direct_message', msg_data, to=f"user_{current_user.id}")
        emit('new_direct_message', msg_data, to=f"user_{recipient_id}")
        
        # Create notification for recipient
        notif = NotificationService.create_notification(
            user_id=recipient_id,
            message=f"New message from {current_user.username}",
            notif_type='message'
        )
        emit('new_notification', notif, to=f"user_{recipient_id}")

def handle_status_change(data):
    if not current_user.is_authenticated:
        return
    status = data.get('status')
    success, res = PresenceService.update_status(current_user.id, status)
    if success:
        emit('user_presence_change', {
            'user_id': current_user.id,
            'username': current_user.username,
            'status': status
        }, broadcast=True)

def handle_typing(data):
    if not current_user.is_authenticated:
        return
    target_type = data.get('target_type') # 'room' or 'user'
    target_id = data.get('target_id')
    if not target_id:
        return

    payload = {
        'user_id': current_user.id,
        'username': current_user.username,
        'target_type': target_type,
        'target_id': target_id
    }

    if target_type == 'room':
        emit('user_typing', payload, to=f"room_{target_id}", include_self=False)
    elif target_type == 'user':
        emit('user_typing', payload, to=f"user_{target_id}")

def handle_stop_typing(data):
    if not current_user.is_authenticated:
        return
    target_type = data.get('target_type')
    target_id = data.get('target_id')
    if not target_id:
        return

    payload = {
        'user_id': current_user.id,
        'username': current_user.username,
        'target_type': target_type,
        'target_id': target_id
    }

    if target_type == 'room':
        emit('user_stop_typing', payload, to=f"room_{target_id}", include_self=False)
    elif target_type == 'user':
        emit('user_stop_typing', payload, to=f"user_{target_id}")

def handle_add_reaction(data):
    if not current_user.is_authenticated:
        return
    message_id = data.get('message_id')
    emoji = data.get('reaction')
    if not message_id or not emoji:
        return

    from app.extensions import db
    from app.models.reaction import MessageReaction
    from app.models.message import Message

    msg = db.session.get(Message, message_id)
    if not msg:
        return

    # Check if reaction exists, toggle it
    existing = MessageReaction.query.filter_by(
        message_id=message_id,
        user_id=current_user.id,
        reaction=emoji
    ).first()

    if existing:
        db.session.delete(existing)
    else:
        new_react = MessageReaction(
            message_id=message_id,
            user_id=current_user.id,
            reaction=emoji
        )
        db.session.add(new_react)

    db.session.commit()

    # Get updated reactions summary
    all_reactions = MessageReaction.query.filter_by(message_id=message_id).all()
    react_summary = {}
    for r in all_reactions:
        react_summary[r.reaction] = react_summary.get(r.reaction, 0) + 1

    payload = {
        'message_id': message_id,
        'reactions': react_summary
    }

    if msg.room_id:
        emit('message_reaction_updated', payload, to=f"room_{msg.room_id}")
    elif msg.conversation_id:
        emit('message_reaction_updated', payload, to=f"user_{msg.sender_id}")
        if msg.sender_id != current_user.id:
            emit('message_reaction_updated', payload, to=f"user_{current_user.id}")

