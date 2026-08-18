from app.repositories.message_repository import MessageRepository
from app.repositories.room_repository import RoomRepository
from app.repositories.user_repository import UserRepository
from app.utils.validators import validate_message_content

class MessageService:
    @staticmethod
    def send_room_message(sender_id, room_id, content):
        valid, result = validate_message_content(content)
        if not valid:
            return False, result, None

        if not RoomRepository.is_member(room_id, sender_id):
            return False, "You must be a member to post in this room.", None

        msg = MessageRepository.create_room_message(sender_id, room_id, result)
        return True, "Message sent.", msg.to_dict()

    @staticmethod
    def send_direct_message(sender_id, recipient_id, content):
        valid, result = validate_message_content(content)
        if not valid:
            return False, result, None

        recipient = UserRepository.get_by_id(recipient_id)
        if not recipient:
            return False, "Recipient user not found.", None

        conv = MessageRepository.get_or_create_conversation(sender_id, recipient_id)
        msg = MessageRepository.create_direct_message(sender_id, conv.id, result)
        return True, "Direct message sent.", msg.to_dict()

    @staticmethod
    def get_room_messages(room_id, user_id, limit=50, before_id=None):
        if not RoomRepository.is_member(room_id, user_id):
            return False, "Access denied to room messages.", []

        messages = MessageRepository.get_room_messages(room_id, limit=limit, before_id=before_id)
        return True, "Success", [m.to_dict() for m in messages]

    @staticmethod
    def get_conversation_messages(user_id, other_user_id, limit=50, before_id=None):
        conv = MessageRepository.get_or_create_conversation(user_id, other_user_id)
        messages = MessageRepository.get_conversation_messages(conv.id, limit=limit, before_id=before_id)
        return True, "Success", conv.id, [m.to_dict() for m in messages]
