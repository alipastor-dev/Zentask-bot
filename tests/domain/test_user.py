import pytest
from src.domain.entities.user import User
from src.domain.exceptions.user_exceptions import InvalidUserDataError

"""Behavioral tests for user entity.
Follows the Arrange-Act-Assert pattern to validate business logic."""


def test_user_creation_success():
    """Checks if a valid user is instantiated correctly."""
    user = User(username="Juanito", user_id=1, telegram_id=123)
    assert user.username == "Juanito"
    assert user.telegram_id == 123


def test_user_empty_username_raises_error():
    """Ensures that empty usernames trigger validation errors."""
    with pytest.raises(InvalidUserDataError, match="The username should not be empty or '.'"):
        User(username=" ", user_id=1, telegram_id=123)


def test_user_placeholder_username_raises_error():
    """Prevents using a single dot as a username."""
    with pytest.raises(InvalidUserDataError, match="The username should not be empty or '.'"):
        User(username=".", user_id=1, telegram_id=123)