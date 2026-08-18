from datetime import datetime, timezone
from app.repositories.user_repository import UserRepository

class PresenceService:
    @staticmethod
    def set_user_online(user_id):
        return UserRepository.update_presence(user_id, status='online', last_seen=datetime.now(timezone.utc))

    @staticmethod
    def set_user_offline(user_id):
        return UserRepository.update_presence(user_id, status='offline', last_seen=datetime.now(timezone.utc))

    @staticmethod
    def update_status(user_id, status):
        if status not in ['online', 'away', 'dnd', 'offline']:
            return False, "Invalid presence status."
        user = UserRepository.update_presence(user_id, status=status, last_seen=datetime.now(timezone.utc))
        if user:
            return True, user.to_dict()
        return False, "User not found."
