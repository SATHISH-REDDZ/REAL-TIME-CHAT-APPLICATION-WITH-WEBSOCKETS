import html
from werkzeug.security import generate_password_hash, check_password_hash
from app.utils.validators import validate_username, validate_password as validate_password_strength

def hash_password(password: str) -> str:
    return generate_password_hash(password)

def verify_password(password_hash: str, password: str) -> bool:
    return check_password_hash(password_hash, password)

def sanitize_input(text: str) -> str:
    if not text:
        return ""
    return html.escape(text.strip())
