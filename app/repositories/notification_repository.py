from app.extensions import db
from app.models.notification import Notification

class NotificationRepository:
    @staticmethod
    def get_user_notifications(user_id, unread_only=False, limit=20):
        q = Notification.query.filter_by(user_id=user_id)
        if unread_only:
            q = q.filter_by(is_read=False)
        return q.order_by(Notification.created_at.desc()).limit(limit).all()

    @staticmethod
    def create_notification(user_id, message, notif_type='message'):
        notif = Notification(
            user_id=user_id,
            message=message,
            type=notif_type,
            is_read=False
        )
        db.session.add(notif)
        db.session.commit()
        return notif

    @staticmethod
    def mark_as_read(notification_id, user_id):
        notif = Notification.query.filter_by(id=notification_id, user_id=user_id).first()
        if notif:
            notif.is_read = True
            db.session.commit()
            return True
        return False

    @staticmethod
    def mark_all_read(user_id):
        Notification.query.filter_by(user_id=user_id, is_read=False).update({'is_read': True})
        db.session.commit()
        return True
