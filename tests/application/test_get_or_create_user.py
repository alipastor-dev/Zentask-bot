import pytest
from src.domain.exceptions.user_exceptions import UserAlreadyExistsError
from src.domain.entities.user import User
from src.infrastructure.repositories.in_memory.in_memory_habit_repository import InMemoryHabitRepository
from src.infrastructure.repositories.in_memory.in_memory_user_repository import InMemoryUserRepository
from src.application.use_cases.get_or_create_user import GetOrCreateUser


def test_create_user():
    telegram_id = 1
    username = "JuanitoAlimaña"
    user_repository = InMemoryUserRepository()
    use_case = GetOrCreateUser(user_repository)
    
    user = use_case.execute(telegram_id, username)

    assert len(user_repository._users) == 1
    assert user.telegram_id == telegram_id
    assert user.username == username


def test_get_existing_users():
    saved_user = User("JuanitoAlimaña", user_id=1, telegram_id=1)
    telegram_id = 1
    username = "JuanitoAlimaña"
    user_repository = InMemoryUserRepository()
    use_case = GetOrCreateUser(user_repository)
    
    user_repository.save_user(saved_user)

    user = use_case.execute(telegram_id, username)

    assert len(user_repository._users) == 1