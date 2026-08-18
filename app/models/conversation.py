from datetime import datetime, timezone
from app.extensions import db

def utc_now():
    return datetime.now(timezone.utc)

class Conversation(db.Model):
    __tablename__ = 'conversations'

    id = db.Column(db.Integer, primary_key=True)
    user_one_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    user_two_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=utc_now)
    updated_at = db.Column(db.DateTime, default=utc_now, onupdate=utc_now)

    # Relationships
    user_one = db.relationship('User', foreign_keys=[user_one_id])
    user_two = db.relationship('User', foreign_keys=[user_two_id])
    messages = db.relationship('Message', backref='conversation', lazy='dynamic', cascade="all, delete-orphan")

    def get_other_user(self, current_user_id):
        if self.user_one_id == current_user_id:
            return self.user_two
        return self.user_one

    def to_dict(self, current_user_id=None):
        data = {
            'id': self.id,
            'user_one_id': self.user_one_id,
            'user_two_id': self.user_two_id,
            'user_one': self.user_one.to_dict() if self.user_one else None,
            'user_two': self.user_two.to_dict() if self.user_two else None,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
        if current_user_id:
            other = self.get_other_user(current_user_id)
            data['other_user'] = other.to_dict() if other else None
        return data
