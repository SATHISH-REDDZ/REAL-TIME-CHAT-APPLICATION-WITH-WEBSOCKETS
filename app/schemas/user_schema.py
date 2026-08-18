class UserSchema:
    @staticmethod
    def dump(user):
        if not user:
            return None
        return user.to_dict()

    @staticmethod
    def dump_many(users):
        return [user.to_dict() for user in users] if users else []
