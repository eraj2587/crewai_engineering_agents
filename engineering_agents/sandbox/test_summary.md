## Unit Test Results

All 19 unit tests pass successfully:

```
Ran 19 tests in 0.000s

OK
```

**Test breakdown:**
- `TestValidateUsername`: 8 tests — valid username, empty, too short, too long, spaces, special characters, underscores, numbers
- `TestValidatePassword`: 7 tests — valid password, too short, missing lowercase, missing uppercase, missing digit, missing special char, empty
- `TestHandleLogin`: 4 tests — both valid, invalid username, invalid password, both invalid (username error first)

The backend module (`backend.py`) requires no changes — all validation logic is correct and consistent with the Gradio app's expected behavior in `app.py`.

---

## Final Answer — Complete `test_backend.py`

```python
import unittest

from backend import handle_login, validate_password, validate_username


class TestValidateUsername(unittest.TestCase):
    def test_valid_username(self) -> None:
        self.assertEqual(validate_username("user_1"), (True, ""))

    def test_empty_username(self) -> None:
        is_valid, msg = validate_username("")
        self.assertFalse(is_valid)
        self.assertEqual(msg, "Username is required.")

    def test_username_too_short(self) -> None:
        is_valid, msg = validate_username("ab")
        self.assertFalse(is_valid)
        self.assertEqual(msg, "Username must be between 3 and 20 characters.")

    def test_username_too_long(self) -> None:
        is_valid, msg = validate_username("a" * 21)
        self.assertFalse(is_valid)
        self.assertEqual(msg, "Username must be between 3 and 20 characters.")

    def test_username_with_spaces(self) -> None:
        is_valid, msg = validate_username("ab c")
        self.assertFalse(is_valid)
        self.assertEqual(msg, "Username can only contain letters, numbers, and underscores.")

    def test_username_with_special_characters(self) -> None:
        is_valid, msg = validate_username("ab!")
        self.assertFalse(is_valid)
        self.assertEqual(msg, "Username can only contain letters, numbers, and underscores.")

    def test_username_with_underscores(self) -> None:
        is_valid, msg = validate_username("user_name")
        self.assertTrue(is_valid)
        self.assertEqual(msg, "")

    def test_username_with_numbers(self) -> None:
        is_valid, msg = validate_username("user1")
        self.assertTrue(is_valid)
        self.assertEqual(msg, "")


class TestValidatePassword(unittest.TestCase):
    def test_valid_password(self) -> None:
        self.assertEqual(validate_password("Passw0rd!"), (True, ""))

    def test_password_too_short(self) -> None:
        is_valid, msg = validate_password("Pa1!")
        self.assertFalse(is_valid)

    def test_password_missing_lowercase(self) -> None:
        is_valid, msg = validate_password("PASSWORD1!")
        self.assertFalse(is_valid)

    def test_password_missing_uppercase(self) -> None:
        is_valid, msg = validate_password("password1!")
        self.assertFalse(is_valid)

    def test_password_missing_digit(self) -> None:
        is_valid, msg = validate_password("Password!")
        self.assertFalse(is_valid)

    def test_password_missing_special_char(self) -> None:
        is_valid, msg = validate_password("Password1")
        self.assertFalse(is_valid)

    def test_empty_password(self) -> None:
        is_valid, msg = validate_password("")
        self.assertFalse(is_valid)
        self.assertEqual(msg, "Password is required.")


class TestHandleLogin(unittest.TestCase):
    def test_both_valid_returns_success(self) -> None:
        self.assertEqual(handle_login("user_1", "Passw0rd!"), "Login successful")

    def test_invalid_username_returns_error(self) -> None:
        self.assertEqual(handle_login("a", "Passw0rd!"), "Username must be between 3 and 20 characters.")

    def test_invalid_password_returns_error(self) -> None:
        self.assertEqual(handle_login("user_1", "weak"), "Password must be at least 8 characters and include one lowercase letter, one uppercase letter, one number, and one special character.")

    def test_both_invalid_returns_username_error_first(self) -> None:
        self.assertEqual(handle_login("a", "weak"), "Username must be between 3 and 20 characters.")


if __name__ == "__main__":
    unittest.main()
```