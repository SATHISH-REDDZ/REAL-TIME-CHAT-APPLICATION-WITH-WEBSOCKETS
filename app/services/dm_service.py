from app.extensions import db
from app.models.conversation import Conversation, ConversationMember
from app.models.message import Message

class DMService:
    @staticmethod
    def get_or_create_conversation(user_id1, user_id2):
        if user_id1 == user_id2:
            return None

        # Check existing conversation
        subq = db.session.query(ConversationMember.conversation_id)\
                         .filter(ConversationMember.user_id.in_([user_id1, user_id2]))\
                         .group_by(ConversationMember.conversation_id)\
                         .having(db.func.count(ConversationMember.user_id) == 2).subquery()

        conv = Conversation.query.filter(Conversation.id.in_(subq)).first()
        if not conv:
            conv = Conversation()
            db.session.add(conv)
            db.session.commit()

            m1 = ConversationMember(conversation_id=conv.id, user_id=user_id1)
            m2 = ConversationMember(conversation_id=conv.id, user_id=user_id2)
            db.session.add_all([m1, m2])
            db.session.commit()

        return conv

    @staticmethod
    def get_user_conversations(user_id):
        memberships = ConversationMember.query.filter_by(user_id=user_id).all()
        conv_ids = [m.conversation_id for m in memberships]
        return Conversation.query.filter(Conversation.id.in_(conv_ids)).all()

    @staticmethod
    def send_direct_message(sender_id, conversation_id, content, reply_to_id=None):
        msg = Message(
            sender_id=sender_id,
            conversation_id=conversation_id,
            content=content,
            reply_to_id=reply_to_id
        )
        db.session.add(msg)
        db.session.commit()
        return msg
