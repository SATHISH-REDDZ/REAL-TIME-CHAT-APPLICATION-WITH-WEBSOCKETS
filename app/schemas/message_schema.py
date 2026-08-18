class MessageSchema:
    @staticmethod
    def dump(message):
        if not message:
            return None
        return message.to_dict()

    @staticmethod
    def dump_many(messages):
        return [msg.to_dict() for msg in messages] if messages else []
