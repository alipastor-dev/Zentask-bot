import pytest
from src.application.use_cases.get_habit import GetHabit
from src.domain.entities.constants import Category, Frequency
from src.application.use_cases.create_habit import CreateHabit
from src.domain.exceptions.habit_exceptions import HabitNotFoundError
from src.domain.exceptions.user_exceptions import UnauthorizedUserError
from src.application.use_cases.get_or_create_user import  GetOrCreateUser
from src.infrastructure.repositories.in_memory.in_memory_habit_repository import InMemoryHabitRepository
from src.infrastructure.repositories.in_memory.in_memory_user_repository import InMemoryUserRepository


def test_get_habit():
    
    # Arrange
    user_repo = InMemoryUserRepository()
    habit_repo = InMemoryHabitRepository()
    get_create_user = GetOrCreateUser(user_repo=user_repo)
    create_habit = CreateHabit(habit_repo=habit_repo, user_repo=user_repo)
    get_habit = GetHabit(user_repo=user_repo, habit_repo=habit_repo)

    user_data = {
        "telegram_id": 3234,
        "username": "JuanitoAlimaña"
    }

    habit_data = {
        "name": "Do push-ups",
        "freq": Frequency.DAILY,
        "description": "Improve my resistence",
        "category": Category.SPORTS }

    # Act
    user = get_create_user.execute(telegram_id=user_data["telegram_id"], username=user_data["username"])
    habit = create_habit.execute(
                                user_id=user.user_id,
                                name=habit_data["name"],
                                description=habit_data["description"],
                                frequency=habit_data["freq"],
                                category=habit_data["category"])

    found_habit = get_habit.execute(user.user_id, habit.id_habit)

    # Assert
    assert found_habit.id_habit == habit.id_habit


def test_habit_not_found():

    # Arrange
    user_repo = InMemoryUserRepository()
    habit_repo = InMemoryHabitRepository()
    get_create_user = GetOrCreateUser(user_repo=user_repo)
    create_habit = CreateHabit(habit_repo=habit_repo, user_repo=user_repo)
    get_habit = GetHabit(user_repo=user_repo, habit_repo=habit_repo)

    user_data = {
        "telegram_id": 5678,
        "username": "JuanitoAlimaña"
    }

    habit_data = {
        "name": "Drink Water",
        "freq": Frequency.DAILY,
        "description": "Maximize health and energy through hydration.",
        "category": Category.HEALTH }

    id_habit_to_get = 999

    # Act
    user = get_create_user.execute(telegram_id=user_data["telegram_id"], username=user_data["username"])
    habit = create_habit.execute(
                                user_id=user.user_id,
                                name=habit_data["name"],
                                description=habit_data["description"],
                                frequency=habit_data["freq"],
                                category=habit_data["category"])

    with pytest.raises(HabitNotFoundError, match=f"Habit not found by {id_habit_to_get}"):
        found_habit = get_habit.execute(id_habit=id_habit_to_get, user_id=user.user_id)


def test_unauthorized_user_habit():
    # Arrange
    user_repo = InMemoryUserRepository()
    habit_repo = InMemoryHabitRepository()
    get_create_user = GetOrCreateUser(user_repo=user_repo)
    create_habit = CreateHabit(habit_repo=habit_repo, user_repo=user_repo)
    get_habit = GetHabit(user_repo=user_repo, habit_repo=habit_repo)

    user_data = {
        "telegram_id": 5678,
        "username": "JuanitoAlimaña"
    }

    unauthorized_user = {
        "telegram_id": 12445,
        "username": "elquees!"
    }

    habit_data = {
        "name": "Drink Water",
        "freq": Frequency.DAILY,
        "description": "Maximize health and energy through hydration.",
        "category": Category.HEALTH}

    # Act
    user = get_create_user.execute(telegram_id=user_data["telegram_id"], username=user_data["username"])
    unauth_user = get_create_user.execute(telegram_id=unauthorized_user["telegram_id"], username=unauthorized_user["username"])

    habit = create_habit.execute(
                                user_id=user.user_id,
                                name=habit_data["name"],
                                description=habit_data["description"],
                                frequency=habit_data["freq"],
                                category=habit_data["category"])

    with pytest.raises(UnauthorizedUserError, match=f"User {unauth_user.username} is not the owner of this habit."):
        found_habit = get_habit.execute(id_habit=habit.id_habit, user_id=unauth_user.user_id)
