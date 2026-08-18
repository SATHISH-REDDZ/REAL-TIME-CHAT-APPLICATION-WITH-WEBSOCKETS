from app.extensions import db
from app.models.user import User
from app.models.room import Room
from app.models.message import Message
from app.models.audit_log import AuditLog

class AdminService:
    @staticmethod
    def get_dashboard_stats():
        return {
            'total_users': User.query.count(),
            'online_users': User.query.filter_by(is_online=True).count(),
            'total_rooms': Room.query.count(),
            'total_messages': Message.query.count()
        }

    @staticmethod
    def set_user_ban(admin_id, user_id, is_banned, reason=''):
        user = db.session.get(User, user_id)
        if not user:
            return False, "User not found."

        user.is_banned = is_banned
        action = "BAN_USER" if is_banned else "UNBAN_USER"

        audit = AuditLog(
            admin_id=admin_id,
            action=action,
            target_type="user",
            target_id=user_id,
            details=f"Reason: {reason}" if reason else f"Ban status changed to {is_banned}"
        )
        db.session.add(audit)
        db.session.commit()
        return True, user
