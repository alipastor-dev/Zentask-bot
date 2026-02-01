from src.domain.entities.habit import Category
from src.domain.entities.user import User
from src.infrastructure.repositories.in_memory.in_memory_habit_repository import InMemoryHabitRepository
from src.infrastructure.repositories.in_memory.in_memory_user_repository import InMemoryUserRepository
from src.application.use_cases.create_habit import CreateHabit


def test_create_habit_successfully():
    # Arrange
    user_repository = InMemoryUserRepository()
    habit_repository = InMemoryHabitRepository()
    use_case = CreateHabit(user_repo=user_repository, 
                           habit_repo=habit_repository)
    
    # Create and save an instance of user
    user = User("JuanitoAlimaña", user_id=1, telegram_id=1)
    user_repository.save_user(user=user)

    name = "Read Python Book"
    user_id = 1
    frequency = "daily"
    category = Category.STUDY
    description = "Reading to improve my knowledge"


    # Act
    created_habit = use_case.execute(user_id=user_id, name=name,
                                     frequency=frequency,
                                     category=category,
                                     description=description)

    # Assert: Verify the outcome
    assert created_habit.name == "Read Python Book"
    assert created_habit.id_habit is not None

    # Verify it's actually in the repository
    assert habit_repository.get_by_id(created_habit.id_habit) is not None
