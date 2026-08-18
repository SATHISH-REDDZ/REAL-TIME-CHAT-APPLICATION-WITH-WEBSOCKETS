import re
from email_validator import validate_email, EmailNotValidError

def validate_username(username):
    if not username or not isinstance(username, str):
        return False, "Username is required."
    username = username.strip()
    if len(username) < 3 or len(username) > 30:
        return False, "Username must be between 3 and 30 characters long."
    if not re.match(r'^[a-zA-Z0-9_-]+$', username):
        return False, "Username can only contain letters, numbers, underscores, and hyphens."
    return True, None

def validate_user_email(email):
    if not email or not isinstance(email, str):
        return False, "Email address is required."
    try:
        valid = validate_email(email.strip(), check_deliverability=False)
        return True, valid.normalized
    except EmailNotValidError as e:
        return False, str(e)

def validate_password(password):
    if not password or not isinstance(password, str):
        return False, "Password is required."
    if len(password) < 6:
        return False, "Password must be at least 6 characters long."
    return True, None

def validate_message_content(content):
    if not content or not isinstance(content, str):
        return False, "Message content cannot be empty."
    content = content.strip()
    if len(content) == 0:
        return False, "Message content cannot be empty."
    if len(content) > 4000:
        return False, "Message content exceeds maximum allowed length (4000 characters)."
    return True, content
