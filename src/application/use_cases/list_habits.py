from src.domain.entities.habit import Habit
from src.domain.repositories.habit_repository import HabitRepository
from src.domain.repositories.user_repository import UserRepository
from src.domain.exceptions.user_exceptions import UserNotFoundError


class ListUserHabits:
    """
    Use case to retrieve all habits associated with a specific user.
    Ensures the user exists before querying the repository.
    """
    def __init__(self, user_repo: UserRepository, habit_repo: HabitRepository) -> None:
        self.user_repo = user_repo
        self.habit_repo = habit_repo

    def execute(self, user_id: int) -> list[Habit]:
        """
        Orchestrates the search of all habits for a given user.

        """
        user_found = self.user_repo.get_by_id(user_id)
        if user_found is None:
            raise UserNotFoundError(f"User does not exist by {user_id}")

        habits = self.habit_repo.get_all_by_user(user_id=user_id)

        return habits
