from app.extensions import db
from app.models.room import Room
from app.models.room_member import RoomMember
from app.models.user import User

class RoomRepository:
    @staticmethod
    def get_by_id(room_id):
        return db.session.get(Room, room_id)

    @staticmethod
    def get_by_name(name):
        return Room.query.filter_by(name=name.strip()).first()

    @staticmethod
    def get_all_public():
        return Room.query.filter(
            (Room.room_type == 'public') | (Room.is_private == False)
        ).order_by(Room.name.asc()).all()

    @staticmethod
    def get_user_rooms(user_id):
        # Rooms user belongs to or public rooms
        memberships = RoomMember.query.filter_by(user_id=user_id).all()
        member_room_ids = [m.room_id for m in memberships]
        return Room.query.filter(
            (Room.id.in_(member_room_ids)) | (Room.room_type == 'public') | (Room.is_private == False)
        ).order_by(Room.name.asc()).all()

    @staticmethod
    def create_room(name, description="", room_type="public", created_by=None):
        is_priv = (room_type == 'private')
        room = Room(
            name=name.strip(),
            description=description,
            room_type=room_type,
            is_private=is_priv,
            created_by=created_by
        )
        db.session.add(room)
        db.session.flush()

        # Add creator as admin member
        if created_by:
            membership = RoomMember(
                room_id=room.id,
                user_id=created_by,
                role='admin'
            )
            db.session.add(membership)

        db.session.commit()
        return room

    @staticmethod
    def add_member(room_id, user_id, role='member'):
        existing = RoomMember.query.filter_by(room_id=room_id, user_id=user_id).first()
        if existing:
            return existing
        membership = RoomMember(room_id=room_id, user_id=user_id, role=role)
        db.session.add(membership)
        db.session.commit()
        return membership

    @staticmethod
    def remove_member(room_id, user_id):
        membership = RoomMember.query.filter_by(room_id=room_id, user_id=user_id).first()
        if membership:
            db.session.delete(membership)
            db.session.commit()
            return True
        return False

    @staticmethod
    def is_member(room_id, user_id):
        room = db.session.get(Room, room_id)
        if not room:
            return False
        if not room.is_private and room.room_type != 'private':
            return True
        return RoomMember.query.filter_by(room_id=room_id, user_id=user_id).first() is not None

    @staticmethod
    def get_members(room_id):
        memberships = RoomMember.query.filter_by(room_id=room_id).all()
        user_ids = [m.user_id for m in memberships]
        return User.query.filter(User.id.in_(user_ids)).all()
