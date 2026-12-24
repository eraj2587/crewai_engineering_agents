# System Design: Simple Login Screen

## Overview

A web application login screen built with Python and Gradio 6. The system validates username and password on button click only, displaying appropriate messages at the bottom of the screen. No database, registration, or session handling is required.

## File Structure

All files in the same directory (no subdirectories/packages):

```
login_app/
├── backend.py          # Validation logic (backend_engineer)
├── app.py              # Gradio UI assembly (frontend_engineer)
├── test_backend.py     # Unit tests for backend (test_engineer)
├── pyproject.toml      # UV project configuration
└── README.md           # Setup and run instructions
```

## Module Assignments

### backend_engineer — `backend.py`

Responsible for all validation logic. Pure Python functions with no Gradio dependencies.

#### Module: `backend`

**Function: `validate_username`**
```python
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
```

**Function: `validate_password`**
```python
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
```

**Function: `handle_login`**
```python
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
```

#### Validation Rules for `validate_username`
1. Username must not be empty or whitespace-only.
2. Username length must be between 3 and 20 characters inclusive.
3. Username must contain only letters (a-z, A-Z), numbers (0-9), and underscores (_).

#### Validation Rules for `validate_password`
1. Password must match the regex: `^(?=.*[a-z])(?=.*[A-Z])(?=.*[0-9])(?=.*[^A-Za-z0-9]).{8,}$`
   - At least 8 characters
   - At least one lowercase letter
   - At least one uppercase letter
   - At least one digit
   - At least one special character (non-alphanumeric)

---

### frontend_engineer — `app.py`

Responsible for the Gradio 6 user interface. All UI layout, component wiring, and event handling.

#### Module: `app`

Imports `validate_username`, `validate_password`, and `handle_login` from `backend`.

#### Gradio 6 API Guidance

- Use `gr.Blocks()` as the main application container (recommended over `gr.Interface` for custom layouts).
- Create components inside a `gr.Blocks()` context using `with gr.Blocks():`.
- **Username field:** `gr.Textbox(label="Username", placeholder="Enter username")`
- **Password field:** `gr.Textbox(label="Password", type="password", placeholder="Enter password")`
  - `type="password"` hides input characters while typing.
- **Login button:** `gr.Button("Login", variant="primary")`
- **Message display:** `gr.Markdown()` or `gr.Textbox(label="Message", interactive=False)` placed at the bottom of the screen.
- **Event wiring:** Use `button.click(fn=..., inputs=[...], outputs=[...])` to bind the login handler.
- **Component updates:** Return strings from the handler function; Gradio 6 automatically updates the output component. Use `gr.update()` only if you need to modify component properties (e.g., visibility) rather than just value.

#### Function: `build_app`
```python
def build_app() -> gr.Blocks:
    """
    Construct and return the Gradio Blocks application.
    
    Returns:
        A configured gr.Blocks instance with all components and event handlers wired.
    """
```

#### UI Layout Structure
1. Header/title (optional `gr.Markdown`)
2. Username `gr.Textbox`
3. Password `gr.Textbox` with `type="password"`
4. Login `gr.Button`
5. Message output `gr.Markdown` or `gr.Textbox` at the bottom

#### Event Handler
```python
def on_login_click(username: str, password: str) -> str:
    """
    Wrapper that calls backend.handle_login and returns the message string.
    Wired to the Login button's click event.
    """
```

---

### test_engineer — `test_backend.py`

Responsible for unit tests covering the backend validation module. Uses only Python's standard library (`unittest`) since no third-party test packages are guaranteed.

#### Module: `test_backend`

Imports `validate_username`, `validate_password`, and `handle_login` from `backend`.

#### Test Class: `TestValidateUsername`
```python
class TestValidateUsername(unittest.TestCase):
    def test_valid_username(self) -> None: ...
    def test_empty_username(self) -> None: ...
    def test_username_too_short(self) -> None: ...
    def test_username_too_long(self) -> None: ...
    def test_username_with_spaces(self) -> None: ...
    def test_username_with_special_characters(self) -> None: ...
    def test_username_with_underscores(self) -> None: ...
    def test_username_with_numbers(self) -> None: ...
```

#### Test Class: `TestValidatePassword`
```python
class TestValidatePassword(unittest.TestCase):
    def test_valid_password(self) -> None: ...
    def test_password_too_short(self) -> None: ...
    def test_password_missing_lowercase(self) -> None: ...
    def test_password_missing_uppercase(self) -> None: ...
    def test_password_missing_digit(self) -> None: ...
    def test_password_missing_special_char(self) -> None: ...
    def test_empty_password(self) -> None: ...
```

#### Test Class: `TestHandleLogin`
```python
class TestHandleLogin(unittest.TestCase):
    def test_both_valid_returns_success(self) -> None: ...
    def test_invalid_username_returns_error(self) -> None: ...
    def test_invalid_password_returns_error(self) -> None: ...
    def test_both_invalid_returns_username_error_first(self) -> None: ...
```

---

## Data Flow

1. User enters username and password in the Gradio UI.
2. User clicks the Login button.
3. `on_login_click` is triggered, calling `backend.handle_login(username, password)`.
4. `handle_login` calls `validate_username`, then `validate_password` (short-circuits on first failure).
5. The resulting message string is returned to the Gradio output component at the bottom of the screen.
6. If both validations pass, the message is `"Login successful"`. Otherwise, a clear error message describes the specific failure.

## Error Messages

- Username empty: `"Username is required."`
- Username too short: `"Username must be between 3 and 20 characters."`
- Username too long: `"Username must be between 3 and 20 characters."`
- Username invalid characters: `"Username can only contain letters, numbers, and underscores."`
- Password empty: `"Password is required."`
- Password invalid: `"Password must be at least 8 characters and include one lowercase letter, one uppercase letter, one number, and one special character."`
- Success: `"Login successful"`

## Gradio 6 Specific Notes for Frontend Engineer

- All files are in the same directory; use plain imports (e.g., `from backend import handle_login`).
- No subdirectories or `__init__.py` files are needed.
- Gradio 6 uses `gr.Blocks()` with context managers (`with gr.Blocks():`) for layout.
- Event binding uses `.click(fn=, inputs=, outputs=)` on button components.
- Password masking is achieved via `gr.Textbox(type="password")`.
- Returning a string from the click handler updates the output component automatically; no need for `gr.update()` unless changing component properties.
- The project uses `uv` for dependency management; ensure `gradio` is listed in `pyproject.toml` dependencies.

## Success Criteria

- Backend validation functions are pure, testable, and correctly implement all stated rules.
- Gradio 6 app renders username field, password field (masked), Login button, and message area.
- Validation triggers only on Login button click, not on field changes.
- Correct error messages appear for each failure mode; `"Login successful"` appears when both pass.
- Unit tests pass for all backend functions.
- Application runs with `uv run app.py` or equivalent in the sandbox.