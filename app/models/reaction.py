from datetime import datetime, timezone
from app.extensions import db

def utc_now():
    return datetime.now(timezone.utc)

class MessageReaction(db.Model):
    __tablename__ = 'message_reactions'

    id = db.Column(db.Integer, primary_key=True)
    message_id = db.Column(db.Integer, db.ForeignKey('messages.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    reaction = db.Column(db.String(30), nullable=False)  # 👍, ❤️, 😂, 🔥, 😮, 😢, 👏
    created_at = db.Column(db.DateTime, default=utc_now)

    user = db.relationship('User', foreign_keys=[user_id])

    __table_args__ = (
        db.UniqueConstraint('message_id', 'user_id', 'reaction', name='_msg_user_reaction_uc'),
    )

    def to_dict(self):
        return {
            'id': self.id,
            'message_id': self.message_id,
            'user_id': self.user_id,
            'username': self.user.username if self.user else '',
            'reaction': self.reaction,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
