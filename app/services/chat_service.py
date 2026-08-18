from datetime import datetime, timezone
from app.extensions import db
from app.models.room import Room
from app.models.message import Message
from app.models.membership import RoomMember
from app.models.message_read import MessageRead

class ChatService:
    @staticmethod
    def get_or_create_room(name, description='', is_private=False, created_by=None):
        room = Room.query.filter_by(name=name).first()
        if not room:
            room = Room(name=name, description=description, is_private=is_private, created_by=created_by)
            db.session.add(room)
            db.session.commit()
            if created_by:
                ChatService.add_user_to_room(created_by, room.id)
        return room

    @staticmethod
    def add_user_to_room(user_id, room_id):
        member = RoomMember.query.filter_by(user_id=user_id, room_id=room_id).first()
        if not member:
            member = RoomMember(user_id=user_id, room_id=room_id)
            db.session.add(member)
            db.session.commit()
        return member

    @staticmethod
    def save_message(sender_id, room_id, content, message_type='text'):
        message = Message(
            sender_id=sender_id,
            room_id=room_id,
            content=content,
            message_type=message_type
        )
        db.session.add(message)
        db.session.commit()
        return message

    @staticmethod
    def get_room_messages(room_id, limit=50):
        return Message.query.filter_by(room_id=room_id)\
                            .order_by(Message.created_at.asc())\
                            .limit(limit).all()

    @staticmethod
    def mark_message_as_read(message_id, user_id):
        existing = MessageRead.query.filter_by(message_id=message_id, user_id=user_id).first()
        if not existing:
            read_record = MessageRead(message_id=message_id, user_id=user_id)
            db.session.add(read_record)
            db.session.commit()
            return read_record
        return existing

    @staticmethod
    def delete_message(message_id, user_id):
        msg = db.session.get(Message, message_id)
        if msg and msg.sender_id == user_id:
            db.session.delete(msg)
            db.session.commit()
            return True
        return False

    @staticmethod
    def edit_message(message_id, user_id, new_content):
        msg = db.session.get(Message, message_id)
        if msg and msg.sender_id == user_id:
            msg.content = new_content
            msg.is_edited = True
            msg.edited_at = datetime.now(timezone.utc)
            db.session.commit()
            return msg
        return None
