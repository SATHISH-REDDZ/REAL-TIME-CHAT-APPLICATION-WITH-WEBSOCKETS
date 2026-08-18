from flask import Blueprint, render_template, request, jsonify, redirect, url_for, flash
from flask_login import login_required, current_user
from app.services.room_service import RoomService
from app.utils.decorators import room_access_required

room_bp = Blueprint('rooms', __name__)
room_routes = room_bp

@room_bp.route('/')
@room_bp.route('/dashboard')
@room_bp.route('/chat')
@login_required
def chat_view():
    rooms = RoomService.get_all_rooms(current_user.id)
    return render_template('chat.html', rooms=rooms, user=current_user)

@room_bp.route('/rooms', methods=['GET'])
@login_required
def rooms_view():
    rooms = RoomService.get_all_rooms(current_user.id)
    return render_template('rooms.html', rooms=rooms)

@room_bp.route('/rooms/create', methods=['GET', 'POST'])
@login_required
def create_room_view():
    if request.method == 'POST':
        name = request.form.get('name')
        description = request.form.get('description', '')
        room_type = request.form.get('room_type', 'public')

        success, message, room_data = RoomService.create_room(
            name=name,
            description=description,
            room_type=room_type,
            created_by=current_user.id
        )
        if success:
            flash('Room created successfully!', 'success')
            return redirect(url_for('rooms.chat_view', room_id=room_data['id']))
        else:
            flash(message, 'danger')

    return render_template('rooms.html', show_create_modal=True)

# API Endpoints
@room_bp.route('/api/rooms', methods=['GET'])
@login_required
def api_get_rooms():
    rooms = RoomService.get_all_rooms(current_user.id)
    return jsonify(rooms), 200

@room_bp.route('/api/rooms', methods=['POST'])
@login_required
def api_create_room():
    data = request.get_json() or {}
    name = data.get('name')
    description = data.get('description', '')
    room_type = data.get('room_type', 'public')

    success, message, room_data = RoomService.create_room(
        name=name,
        description=description,
        room_type=room_type,
        created_by=current_user.id
    )
    if success:
        return jsonify(room_data), 201
    return jsonify({'error': message, 'status': 400}), 400

@room_bp.route('/api/rooms/<int:room_id>', methods=['GET'])
@login_required
@room_access_required
def api_get_room(room_id):
    room_data, error = RoomService.get_room_details(room_id, current_user.id)
    if error:
        return jsonify({'error': error, 'status': 404}), 404
    return jsonify(room_data), 200

@room_bp.route('/api/rooms/<int:room_id>/join', methods=['POST'])
@login_required
def api_join_room(room_id):
    success, message = RoomService.join_room(room_id, current_user.id)
    if success:
        return jsonify({'success': True, 'message': message}), 200
    return jsonify({'error': message, 'status': 400}), 400

@room_bp.route('/api/rooms/<int:room_id>/leave', methods=['POST'])
@login_required
def api_leave_room(room_id):
    success, message = RoomService.leave_room(room_id, current_user.id)
    if success:
        return jsonify({'success': True, 'message': message}), 200
    return jsonify({'error': message, 'status': 400}), 400
