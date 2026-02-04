import pytest
from src.application.use_cases.log_habit_completion import LogHabitCompletion
from src.application.use_cases.create_habit import CreateHabit
from src.application.use_cases.get_or_create_user import GetOrCreateUser
from src.infrastructure.repositories.in_memory.in_memory_habit_repository import InMemoryHabitRepository
from src.infrastructure.repositories.in_memory.in_memory_user_repository import InMemoryUserRepository
from src.domain.entities.constants import Category, Frequency

def test_log_habit_completion_success():
    # Arrange
    user_repo = InMemoryUserRepository()
    habit_repo = InMemoryHabitRepository()
    
    get_create_user = GetOrCreateUser(user_repo=user_repo)
    create_habit = CreateHabit(habit_repo=habit_repo, user_repo=user_repo)
    log_completion = LogHabitCompletion(habit_repo=habit_repo, user_repo=user_repo)

    user_data = {
        "telegram_id": 3234,
        "username": "JuanitoAlimaña"
    }

    habit_data = {
        "name": "Do push-ups",
        "freq": Frequency.DAILY,
        "description": "Improve my resistence",
        "category": Category.SPORTS }
    
    user = get_create_user.execute(user_data["telegram_id"], user_data["username"])
    habit = create_habit.execute(
                                user_id=user.user_id,
                                name=habit_data["name"],
                                description=habit_data["description"],
                                frequency=habit_data["freq"],
                                category=habit_data["category"])

    # Act
    completion_log = log_completion.execute(
        user_id=user.user_id,
        habit_id=habit.id_habit,
        note="Done with effort!"
    )

    # Assert
    assert completion_log.id_habit == habit.id_habit
    assert completion_log.note == "Done with effort!"
    assert len(habit_repo._logs) == 1