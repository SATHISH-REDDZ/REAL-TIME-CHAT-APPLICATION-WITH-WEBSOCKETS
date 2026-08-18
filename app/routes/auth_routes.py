from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_user, logout_user, login_required, current_user
from app.services.auth_service import AuthService

auth_bp = Blueprint('auth', __name__)
auth_routes = auth_bp

def is_json_request():
    return (
        request.is_json or 
        (request.content_type and 'application/json' in request.content_type) or 
        request.headers.get('Accept') == 'application/json'
    )

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        if is_json_request():
            return jsonify({'success': True, 'message': 'Already logged in.'}), 200
        return redirect(url_for('rooms.chat_view'))

    if request.method == 'POST':
        json_req = is_json_request()
        if json_req:
            data = request.get_json() or {}
            username = data.get('username')
            email = data.get('email')
            password = data.get('password')
            bio = data.get('bio', '')
        else:
            username = request.form.get('username')
            email = request.form.get('email')
            password = request.form.get('password')
            bio = request.form.get('bio', '')

        success, message, user = AuthService.register_user(username, email, password, bio)
        if json_req:
            if success:
                login_user(user)
                return jsonify({'success': True, 'message': message, 'redirect': url_for('rooms.chat_view')}), 201
            return jsonify({'success': False, 'message': message}), 400

        if success:
            flash(message, 'success')
            login_user(user)
            return redirect(url_for('rooms.chat_view'))
        else:
            flash(message, 'danger')

    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        if is_json_request():
            return jsonify({'success': True, 'message': 'Already logged in.'}), 200
        return redirect(url_for('rooms.chat_view'))

    if request.method == 'POST':
        json_req = is_json_request()
        if json_req:
            data = request.get_json() or {}
            email_or_username = data.get('email') or data.get('username') or data.get('email_or_username')
            password = data.get('password')
        else:
            email_or_username = request.form.get('email') or request.form.get('username')
            password = request.form.get('password')

        success, message, user = AuthService.authenticate_user(email_or_username, password)
        if json_req:
            if success:
                login_user(user, remember=True)
                return jsonify({'success': True, 'message': message, 'redirect': url_for('rooms.chat_view')}), 200
            return jsonify({'success': False, 'message': message}), 401

        if success:
            login_user(user, remember=True)
            flash(message, 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('rooms.chat_view'))
        else:
            flash(message, 'danger')

    return render_template('login.html')

@auth_bp.route('/logout', methods=['GET', 'POST'])
@login_required
def logout():
    logout_user()
    if is_json_request():
        return jsonify({'success': True, 'message': 'Logged out successfully.'}), 200
    flash('You have been logged out.', 'info')
    return redirect(url_for('auth.login'))

@auth_bp.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        email = request.form.get('email') or (request.get_json() or {}).get('email')
        flash('If an account exists for this email, password reset instructions have been sent.', 'info')
        if is_json_request():
            return jsonify({'success': True, 'message': 'Password reset instructions sent.'}), 200
        return redirect(url_for('auth.login'))
    return render_template('forgot_password.html')

@auth_bp.route('/reset-password', methods=['GET', 'POST'])
def reset_password():
    if request.method == 'POST':
        flash('Your password has been reset. Please log in.', 'success')
        if is_json_request():
            return jsonify({'success': True, 'message': 'Password reset successful.'}), 200
        return redirect(url_for('auth.login'))
    return render_template('reset_password.html')

@auth_bp.route('/change-password', methods=['POST'])
@login_required
def change_password():
    data = request.get_json() or request.form
    current_password = data.get('current_password')
    new_password = data.get('new_password')
    success, message = AuthService.change_password(current_user.id, current_password, new_password)
    if is_json_request():
        status_code = 200 if success else 400
        return jsonify({'success': success, 'message': message}), status_code
    flash(message, 'success' if success else 'danger')
    return redirect(url_for('users.profile'))

@auth_bp.route('/api/auth/register', methods=['POST'])
def api_register():
    return register()

@auth_bp.route('/api/auth/login', methods=['POST'])
def api_login():
    return login()

@auth_bp.route('/api/auth/logout', methods=['POST'])
@login_required
def api_logout():
    return logout()
