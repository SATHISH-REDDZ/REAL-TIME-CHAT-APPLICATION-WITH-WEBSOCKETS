from datetime import datetime, timezone
from app.extensions import db
from app.models.user import User

class UserRepository:
    @staticmethod
    def get_by_id(user_id):
        return db.session.get(User, user_id)

    @staticmethod
    def get_by_email(email):
        return User.query.filter_by(email=email.lower().strip()).first()

    @staticmethod
    def get_by_username(username):
        return User.query.filter_by(username=username.strip()).first()

    @staticmethod
    def search_users(query, current_user_id=None, limit=20):
        q = User.query.filter(User.username.ilike(f"%{query}%"))
        if current_user_id:
            q = q.filter(User.id != current_user_id)
        return q.limit(limit).all()

    @staticmethod
    def get_all_users(exclude_id=None):
        query = User.query
        if exclude_id:
            query = query.filter(User.id != exclude_id)
        return query.order_by(User.username.asc()).all()

    @staticmethod
    def create_user(username, email, password, bio=""):
        user = User(
            username=username.strip(),
            email=email.lower().strip(),
            bio=bio,
            status='offline'
        )
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        return user

    @staticmethod
    def update_presence(user_id, status, last_seen=None):
        user = db.session.get(User, user_id)
        if user:
            user.status = status
            user.last_seen = last_seen or datetime.now(timezone.utc)
            db.session.commit()
        return user

    @staticmethod
    def update_profile(user_id, username=None, bio=None, status=None):
        user = db.session.get(User, user_id)
        if not user:
            return None
        if username:
            user.username = username.strip()
        if bio is not None:
            user.bio = bio
        if status:
            user.status = status
        user.updated_at = datetime.now(timezone.utc)
        db.session.commit()
        return user
