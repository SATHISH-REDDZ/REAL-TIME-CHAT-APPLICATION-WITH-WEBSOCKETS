from app.repositories.notification_repository import NotificationRepository

class NotificationService:
    @staticmethod
    def get_user_notifications(user_id, unread_only=False):
        notifications = NotificationRepository.get_user_notifications(user_id, unread_only=unread_only)
        return [n.to_dict() for n in notifications]

    @staticmethod
    def create_notification(user_id, message, notif_type='message'):
        notif = NotificationRepository.create_notification(user_id, message, notif_type=notif_type)
        return notif.to_dict()

    @staticmethod
    def mark_as_read(notification_id, user_id):
        return NotificationRepository.mark_as_read(notification_id, user_id)

    @staticmethod
    def mark_all_read(user_id):
        return NotificationRepository.mark_all_read(user_id)
