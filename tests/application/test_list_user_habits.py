import pytest
from src.domain.entities.constants import Category, Frequency
from src.application.use_cases.create_habit import CreateHabit
from src.application.use_cases.get_or_create_user import GetOrCreateUser
from src.infrastructure.repositories.in_memory.in_memory_habit_repository import InMemoryHabitRepository
from src.infrastructure.repositories.in_memory.in_memory_user_repository import InMemoryUserRepository
from src.application.use_cases.list_habits import ListUserHabits


def test_list_habits():
    # Arrange
    user_repo = InMemoryUserRepository()
    habit_repo = InMemoryHabitRepository()
    get_create_user = GetOrCreateUser(user_repo=user_repo)
    create_habit = CreateHabit(habit_repo=habit_repo, user_repo=user_repo)
    list_user_habits = ListUserHabits(habit_repo=habit_repo, user_repo=user_repo)

    user_data = {
        "telegram_id": 10,
        "username": "JuanitoAlimaña"
    }

    habit_data = {
        "name": "Take pills",
        "freq": Frequency.DAILY,
        "description": "Improve my health",
        "category": Category.HEALTH
    }

    second_habit_data = {
        "name": "Read a book",
        "freq": Frequency.MONTHLY,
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
                                category=habit_data["category"])
    second_habit = create_habit.execute(
                                user_id=user.user_id,
                                name=second_habit_data["name"],
                                description=second_habit_data["description"],
                                frequency=second_habit_data["freq"],
                                category=second_habit_data["category"])
    

    list_habits = list_user_habits.execute(user.user_id)

    # Assert
    assert len(list_habits) == 2
    assert list_habits[0].name == habit_data["name"]
    assert list_habits[1].name == second_habit_data["name"]
    assert list_habits[0].user_id == user.user_id


def test_empty_list_habits():
    # Arrange
    user_repo = InMemoryUserRepository()
    habit_repo = InMemoryHabitRepository()
    get_create_user = GetOrCreateUser(user_repo=user_repo)
    list_user_habits = ListUserHabits(habit_repo=habit_repo, user_repo=user_repo)

    user_data = {
        "telegram_id": 55,
        "username": "Elquees"
    }

    # Act 

    user = get_create_user.execute(telegram_id=user_data["telegram_id"], username=user_data["username"])

    list_habits = list_user_habits.execute(user.user_id)

    # Assert
    assert len(list_habits) == 0
