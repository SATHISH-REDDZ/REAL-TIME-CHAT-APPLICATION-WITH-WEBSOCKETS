from flask_login import current_user
from flask_socketio import emit
from app.extensions import db
from app.models.reaction import MessageReaction

def register_reaction_events(socketio):

    @socketio.on("add_reaction")
    def handle_add_reaction(data):
        if not current_user.is_authenticated:
            return
        message_id = data.get("message_id")
        reaction_emoji = data.get("reaction")
        room_name = data.get("room")

        if not message_id or not reaction_emoji:
            return

        existing = MessageReaction.query.filter_by(
            message_id=message_id,
            user_id=current_user.id,
            reaction=reaction_emoji
        ).first()

        if not existing:
            rec = MessageReaction(
                message_id=message_id,
                user_id=current_user.id,
                reaction=reaction_emoji
            )
            db.session.add(rec)
            db.session.commit()

            emit("reaction_added", {
                "message_id": message_id,
                "user_id": current_user.id,
                "username": current_user.username,
                "reaction": reaction_emoji,
                "room": room_name
            }, room=room_name)

    @socketio.on("remove_reaction")
    def handle_remove_reaction(data):
        if not current_user.is_authenticated:
            return
        message_id = data.get("message_id")
        reaction_emoji = data.get("reaction")
        room_name = data.get("room")

        existing = MessageReaction.query.filter_by(
            message_id=message_id,
            user_id=current_user.id,
            reaction=reaction_emoji
        ).first()

        if existing:
            db.session.delete(existing)
            db.session.commit()

            emit("reaction_removed", {
                "message_id": message_id,
                "user_id": current_user.id,
                "username": current_user.username,
                "reaction": reaction_emoji,
                "room": room_name
            }, room=room_name)
