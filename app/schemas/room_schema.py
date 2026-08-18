class RoomSchema:
    @staticmethod
    def dump(room):
        if not room:
            return None
        return room.to_dict()

    @staticmethod
    def dump_many(rooms):
        return [r.to_dict() for r in rooms] if rooms else []
