from flask import Blueprint, render_template, request, jsonify, flash, redirect, url_for
from flask_login import login_required, current_user
from app.services.user_service import UserService
from app.services.presence_service import PresenceService

user_bp = Blueprint('users', __name__)
user_routes = user_bp

@user_bp.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'success', 'websocket': 'enabled'}), 200

@user_bp.route('/profile', methods=['GET'])
@login_required
def profile():
    user_data = UserService.get_user_profile(current_user.id)
    return render_template('profile.html', user=user_data)

@user_bp.route('/profile/edit', methods=['POST'])
@login_required
def edit_profile():
    if request.is_json:
        data = request.get_json() or {}
    else:
        data = request.form.to_dict()

    username = data.get('username')
    bio = data.get('bio')
    status = data.get('status')

    success, result = UserService.update_user_profile(current_user.id, username=username, bio=bio, status=status)
    if request.is_json:
        if success:
            return jsonify({'success': True, 'user': result}), 200
        return jsonify({'success': False, 'message': result}), 400

    if success:
        flash('Profile updated successfully!', 'success')
    else:
        flash(result, 'danger')
    return redirect(url_for('users.profile'))

@user_bp.route('/api/users', methods=['GET'])
@login_required
def get_users():
    query = request.args.get('q', '').strip()
    if query:
        users = UserService.search_users(query, current_user_id=current_user.id)
    else:
        users = UserService.get_all_users(exclude_id=current_user.id)
    return jsonify(users), 200

@user_bp.route('/api/users/<int:user_id>', methods=['GET'])
@login_required
def get_user_by_id(user_id):
    user_data = UserService.get_user_profile(user_id)
    if not user_data:
        return jsonify({'error': 'User not found', 'status': 404}), 404
    return jsonify(user_data), 200

@user_bp.route('/api/users/<int:user_id>', methods=['PUT'])
@login_required
def update_user_by_id(user_id):
    if current_user.id != user_id:
        return jsonify({'error': 'Forbidden', 'status': 403}), 403

    data = request.get_json() or {}
    success, result = UserService.update_user_profile(
        user_id,
        username=data.get('username'),
        bio=data.get('bio'),
        status=data.get('status')
    )
    if success:
        return jsonify(result), 200
    return jsonify({'error': result, 'status': 400}), 400
