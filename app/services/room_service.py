from app.repositories.room_repository import RoomRepository

class RoomService:
    @staticmethod
    def get_all_rooms(user_id=None):
        if user_id:
            rooms = RoomRepository.get_user_rooms(user_id)
        else:
            rooms = RoomRepository.get_all_public()
        return [r.to_dict() for r in rooms]

    @staticmethod
    def get_room_details(room_id, user_id=None):
        room = RoomRepository.get_by_id(room_id)
        if not room:
            return None, "Room not found."

        if room.is_private or room.room_type == 'private':
            if not user_id or not RoomRepository.is_member(room_id, user_id):
                return None, "Access denied. Private room."

        data = room.to_dict()
        members = RoomRepository.get_members(room_id)
        data['members'] = [m.to_dict() for m in members]
        return data, None

    @staticmethod
    def create_room(name, description="", room_type="public", created_by=None):
        if not name or len(name.strip()) < 2:
            return False, "Room name must be at least 2 characters long.", None

        existing = RoomRepository.get_by_name(name)
        if existing:
            return False, "A room with this name already exists.", None

        room = RoomRepository.create_room(
            name=name,
            description=description,
            room_type=room_type,
            created_by=created_by
        )
        return True, "Room created successfully.", room.to_dict()

    @staticmethod
    def join_room(room_id, user_id):
        room = RoomRepository.get_by_id(room_id)
        if not room:
            return False, "Room not found."

        if (room.is_private or room.room_type == 'private') and room.created_by != user_id:
            return False, "Cannot join private room without an invite."

        RoomRepository.add_member(room_id, user_id)
        return True, "Successfully joined room."

    @staticmethod
    def leave_room(room_id, user_id):
        success = RoomRepository.remove_member(room_id, user_id)
        if success:
            return True, "Successfully left room."
        return False, "Not a member of this room."
