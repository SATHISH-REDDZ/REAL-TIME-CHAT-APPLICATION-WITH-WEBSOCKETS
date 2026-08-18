from datetime import datetime
from app.extensions import db
from app.models.message import Message
from app.models.conversation import Conversation

class MessageRepository:
    @staticmethod
    def get_by_id(message_id):
        return db.session.get(Message, message_id)

    @staticmethod
    def get_room_messages(room_id, limit=50, before_id=None):
        q = Message.query.filter_by(room_id=room_id)
        if before_id:
            q = q.filter(Message.id < before_id)
        return q.order_by(Message.created_at.asc()).limit(limit).all()

    @staticmethod
    def get_conversation_messages(conversation_id, limit=50, before_id=None):
        q = Message.query.filter_by(conversation_id=conversation_id)
        if before_id:
            q = q.filter(Message.id < before_id)
        return q.order_by(Message.created_at.asc()).limit(limit).all()

    @staticmethod
    def create_room_message(sender_id, room_id, content, message_type='text'):
        msg = Message(
            sender_id=sender_id,
            room_id=room_id,
            content=content,
            message_type=message_type
        )
        db.session.add(msg)
        db.session.commit()
        return msg

    @staticmethod
    def create_direct_message(sender_id, conversation_id, content, message_type='text'):
        msg = Message(
            sender_id=sender_id,
            conversation_id=conversation_id,
            content=content,
            message_type=message_type
        )
        db.session.add(msg)
        db.session.commit()
        return msg

    @staticmethod
    def get_or_create_conversation(user_one_id, user_two_id):
        # Guarantee deterministic order for user_one_id < user_two_id
        u1, u2 = min(user_one_id, user_two_id), max(user_one_id, user_two_id)
        conv = Conversation.query.filter_by(user_one_id=u1, user_two_id=u2).first()
        if not conv:
            conv = Conversation(user_one_id=u1, user_two_id=u2)
            db.session.add(conv)
            db.session.commit()
        return conv

    @staticmethod
    def get_user_conversations(user_id):
        return Conversation.query.filter(
            (Conversation.user_one_id == user_id) | (Conversation.user_two_id == user_id)
        ).order_by(Conversation.updated_at.desc()).all()
