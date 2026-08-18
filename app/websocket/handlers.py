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
