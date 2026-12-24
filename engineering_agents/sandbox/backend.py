import re

# Regex for password: at least 8 chars, one lowercase, one uppercase, one digit, one special (non-alphanumeric)
PASSWORD_PATTERN = re.compile(
    r"^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[^A-Za-z0-9]).{8,}$"
)


def validate_username(username: str) -> tuple[bool, str]:
    """
    Validate the username field.

    Args:
        username: The username string to validate.

    Returns:
        A tuple of (is_valid, error_message).
        is_valid is True if username passes all checks.
        error_message is empty string if valid, otherwise contains the specific failure reason.
    """
    # Check empty or whitespace-only
    if not username or username.strip() == "":
        return (False, "Username is required.")
    # Check length between 3 and 20 inclusive
    if len(username) < 3:
        return (False, "Username must be between 3 and 20 characters.")
    if len(username) > 20:
        return (False, "Username must be between 3 and 20 characters.")
    # Check allowed characters: letters, digits, underscores only
    if not re.fullmatch(r"[a-zA-Z0-9_]+", username):
        return (False, "Username can only contain letters, numbers, and underscores.")
    return (True, "")


def validate_password(password: str) -> tuple[bool, str]:
    """
    Validate the password field against the required regex.

    Regex: ^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[^A-Za-z0-9]).{8,}$
    
    Args:
        password: The password string to validate.

    Returns:
        A tuple of (is_valid, error_message).
        is_valid is True if password passes all checks.
        error_message is empty string if valid, otherwise contains the specific failure reason.
    """
    # Empty password
    if not password:
        return (False, "Password is required.")
    # Must be at least 8 characters
    if len(password) < 8:
        return (False, "Password must be at least 8 characters and include one lowercase letter, one uppercase letter, one number, and one special character.")
    # At least one lowercase letter
    if not re.search(r"[a-z]", password):
        return (False, "Password must be at least 8 characters and include one lowercase letter, one uppercase letter, one number, and one special character.")
    # At least one uppercase letter
    if not re.search(r"[A-Z]", password):
        return (False, "Password must be at least 8 characters and include one lowercase letter, one uppercase letter, one number, and one special character.")
    # At least one digit
    if not re.search(r"[0-9]", password):
        return (False, "Password must be at least 8 characters and include one lowercase letter, one uppercase letter, one number, and one special character.")
    # At least one special character (non-alphanumeric)
    if not re.search(r"[^A-Za-z0-9]", password):
        return (False, "Password must be at least 8 characters and include one lowercase letter, one uppercase letter, one number, and one special character.")
    return (True, "")


def handle_login(username: str, password: str) -> str:
    """
    Orchestrate username and password validation.
    Called when the Login button is clicked.

    Args:
        username: The username string from the UI.
        password: The password string from the UI.

    Returns:
        A display message string: either an error message or "Login successful".
    """
    is_user_valid, user_msg = validate_username(username)
    if not is_user_valid:
        return user_msg
    is_pass_valid, pass_msg = validate_password(password)
    if not is_pass_valid:
        return pass_msg
    return "Login successful"
