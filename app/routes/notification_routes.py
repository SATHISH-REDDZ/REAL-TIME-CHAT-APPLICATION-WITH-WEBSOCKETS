from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app.services.notification_service import NotificationService

notification_bp = Blueprint('notification_routes', __name__)

@notification_bp.route('/api/notifications', methods=['GET'])
@login_required
def api_get_notifications():
    unread_only = request.args.get('unread_only', 'false').lower() in ('true', '1')
    notifications = NotificationService.get_user_notifications(current_user.id, unread_only=unread_only)
    return jsonify(notifications), 200

@notification_bp.route('/api/notifications/<int:notification_id>/read', methods=['PUT', 'POST'])
@login_required
def api_mark_notification_read(notification_id):
    success = NotificationService.mark_as_read(notification_id, current_user.id)
    if success:
        return jsonify({'success': True}), 200
    return jsonify({'error': 'Notification not found or access denied', 'status': 404}), 404

@notification_bp.route('/api/notifications/read-all', methods=['POST'])
@login_required
def api_mark_all_read():
    NotificationService.mark_all_read(current_user.id)
    return jsonify({'success': True}), 200
