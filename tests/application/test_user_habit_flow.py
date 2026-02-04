import pytest
from src.domain.entities.constants import Category, Frequency
from src.infrastructure.repositories.in_memory.in_memory_habit_repository import InMemoryHabitRepository
from src.infrastructure.repositories.in_memory.in_memory_user_repository import InMemoryUserRepository
from src.application.use_cases.get_or_create_user import GetOrCreateUser
from src.application.use_cases.create_habit import CreateHabit

"""Behavioral tests for user-habit flow.
Follows the Arrange-Act-Assert pattern to validate business logic."""


def test_user_habit_flow():
    # Arrange
    user_repo = InMemoryUserRepository()
    habit_repo = InMemoryHabitRepository()
    get_create_user = GetOrCreateUser(user_repo=user_repo)
    create_habit = CreateHabit(user_repo=user_repo, habit_repo=habit_repo)

    user_data = {
        "telegram_id": 10,
        "username": "JuanitoAlimaña"
    }
    habit_data = {
        "name": "Read 10 books",
        "freq": Frequency.CUSTOM,
        "description": "Improve my knowledge",
        "category": Category.STUDY
    }

    # Act
    user = get_create_user.execute(telegram_id=user_data["telegram_id"], username=user_data["username"])
    habit = create_habit.execute(
        user_id=user.user_id,
        name=habit_data["name"],
        description=habit_data["description"],
        frequency=habit_data["freq"],
        category=habit_data["category"]
    )

    # Assert
    assert len(habit_repo._habits) == 1
    assert len(user_repo._users) == 1
    assert habit.user_id == user.user_id
