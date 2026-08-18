from app.repositories.user_repository import UserRepository

class UserService:
    @staticmethod
    def get_user_profile(user_id):
        user = UserRepository.get_by_id(user_id)
        if not user:
            return None
        return user.to_dict()

    @staticmethod
    def update_user_profile(user_id, username=None, bio=None, status=None):
        if username:
            existing = UserRepository.get_by_username(username)
            if existing and existing.id != user_id:
                return False, "Username is already taken."

        user = UserRepository.update_profile(user_id, username=username, bio=bio, status=status)
        if not user:
            return False, "User not found."
        return True, user.to_dict()

    @staticmethod
    def search_users(query, current_user_id=None):
        users = UserRepository.search_users(query, current_user_id=current_user_id)
        return [u.to_dict() for u in users]

    @staticmethod
    def get_all_users(exclude_id=None):
        users = UserRepository.get_all_users(exclude_id=exclude_id)
        return [u.to_dict() for u in users]
