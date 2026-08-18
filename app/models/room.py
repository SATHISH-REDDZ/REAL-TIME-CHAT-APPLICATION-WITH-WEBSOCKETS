from datetime import datetime, timezone
from app.extensions import db

def utc_now():
    return datetime.now(timezone.utc)

class Room(db.Model):
    __tablename__ = 'rooms'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False, unique=True, index=True)
    description = db.Column(db.String(255), default='')
    room_type = db.Column(db.String(20), default='public')  # 'public', 'private'
    is_private = db.Column(db.Boolean, default=False)
    created_by = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True)
    created_at = db.Column(db.DateTime, default=utc_now)

    # Relationships
    messages = db.relationship('Message', backref='room', lazy='dynamic', cascade="all, delete-orphan")
    memberships = db.relationship('RoomMember', backref='room', lazy='dynamic', cascade="all, delete-orphan")
    creator = db.relationship('User', foreign_keys=[created_by])

    def __init__(self, **kwargs):
        if 'room_type' in kwargs:
            kwargs['is_private'] = (kwargs['room_type'] == 'private')
        elif 'is_private' in kwargs:
            kwargs['room_type'] = 'private' if kwargs['is_private'] else 'public'
        super(Room, self).__init__(**kwargs)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'room_type': self.room_type or ('private' if self.is_private else 'public'),
            'is_private': self.is_private or (self.room_type == 'private'),
            'created_by': self.created_by,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

    def __repr__(self):
        return f'<Room {self.name}>'
