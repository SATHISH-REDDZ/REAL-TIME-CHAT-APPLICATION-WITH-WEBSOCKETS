from app.repositories.user_repository import UserRepository
from app.utils.validators import validate_username, validate_user_email, validate_password

class AuthService:
    @staticmethod
    def register_user(username, email, password, bio=""):
        # Validate inputs
        valid_un, msg_un = validate_username(username)
        if not valid_un:
            return False, msg_un, None

        valid_em, clean_email_or_msg = validate_user_email(email)
        if not valid_em:
            return False, clean_email_or_msg, None
        clean_email = clean_email_or_msg

        valid_pw, msg_pw = validate_password(password)
        if not valid_pw:
            return False, msg_pw, None

        # Check existing user
        if UserRepository.get_by_email(clean_email):
            return False, "An account with this email already exists.", None

        if UserRepository.get_by_username(username):
            return False, "This username is already taken.", None

        user = UserRepository.create_user(username=username, email=clean_email, password=password, bio=bio)
        return True, "Registration successful!", user

    @staticmethod
    def authenticate_user(email_or_username, password):
        if not email_or_username or not password:
            return False, "Email/Username and password are required.", None

        user = UserRepository.get_by_email(email_or_username)
        if not user:
            user = UserRepository.get_by_username(email_or_username)

        if not user or not user.check_password(password):
            return False, "Invalid email/username or password.", None

        return True, "Authentication successful.", user

    @staticmethod
    def change_password(user_id, current_password, new_password):
        user = UserRepository.get_by_id(user_id)
        if not user:
            return False, "User not found."

        if not user.check_password(current_password):
            return False, "Current password is incorrect."

        valid_pw, msg_pw = validate_password(new_password)
        if not valid_pw:
            return False, msg_pw

        user.set_password(new_password)
        from app.extensions import db
        db.session.commit()
        return True, "Password changed successfully."
