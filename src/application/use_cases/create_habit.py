from src.domain.repositories.habit_repository import HabitRepository
from src.domain.repositories.user_repository import UserRepository
from src.domain.entities.habit import Habit
from src.domain.entities.constants import Category, Frequency

from src.domain.exceptions.user_exceptions import UserNotFoundError


class CreateHabit():
    """
    Use case for registering a new habit.
    Validates user existence before delegating persistence to the repository.
    """
    def __init__(self, user_repo: UserRepository, habit_repo: HabitRepository) -> None:
        self.user_repo = user_repo
        self.habit_repo = habit_repo

    def execute(self, user_id: int, name: str, frequency: Frequency, category: Category, description: str) -> Habit:
        
        """Orchestrates habit creation: validates owner, instantiates entity, and persists it."""

        user_found = self.user_repo.get_by_id(user_id)
        if user_found is None:
            raise UserNotFoundError(f"User does not exist by {user_id}")

        new_habit = Habit(
            name=name,
            frequency=frequency,
            id_habit=None,
            user_id=user_id,
            category=category,
            description=description
        ) 

        return self.habit_repo.save_habit(new_habit)
