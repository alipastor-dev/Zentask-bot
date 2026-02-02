import pytest
from src.domain.entities.user import User
from src.infrastructure.repositories.in_memory.in_memory_user_repository import InMemoryUserRepository
from src.application.use_cases.get_or_create_user import GetOrCreateUser

"""Behavioral tests for GetOrCreateUser
Follows the Arrange-Act-Assert pattern to validate business logic."""


def test_create_user():
    # Arrange
    telegram_id = 1
    username = "JuanitoAlimaña"
    user_repository = InMemoryUserRepository()
    use_case = GetOrCreateUser(user_repository)

    # Act
    user = use_case.execute(telegram_id, username)

    # Assert
    assert len(user_repository._users) == 1
    assert user.telegram_id == telegram_id
    assert user.username == username


def test_get_existing_users():
    # Arrange
    saved_user = User("JuanitoAlimaña", user_id=1, telegram_id=1)
    telegram_id = 1
    username = "JuanitoAlimaña"
    user_repository = InMemoryUserRepository()
    use_case = GetOrCreateUser(user_repository)

     # Act
    user_repository.save_user(saved_user)
    user = use_case.execute(telegram_id, username)

    # Assert
    assert len(user_repository._users) == 1