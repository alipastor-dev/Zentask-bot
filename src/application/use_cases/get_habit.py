from src.domain.repositories.habit_repository import HabitRepository
from src.domain.repositories.user_repository import UserRepository
from src.domain.entities.habit import Habit
from src.domain.exceptions.user_exceptions import UnauthorizedUserError, UserNotFoundError
from src.domain.exceptions.habit_exceptions import HabitNotFoundError


class GetHabit():
    """
    Use case to retrieve a specific habit for a given user.
    Ensures that the habit exists and belongs to the requesting user
    to maintain data privacy and integrity.
    """
    def __init__(self, user_repo: UserRepository, habit_repo: HabitRepository) -> None:
        self.user_repo = user_repo
        self.habit_repo = habit_repo

    def execute(self, user_id: int, id_habit: int) -> Habit:

        """Orchestrates the search of an specific habit."""

        user_found = self.user_repo.get_by_id(user_id)
        if user_found is None:
            raise UserNotFoundError(f"User does not exist by {user_id}")

        habit_found = self.habit_repo.get_by_id(id_habit)
        if habit_found is None:
            raise HabitNotFoundError(f"Habit not found by {id_habit}")

        if habit_found.user_id != user_id:
            raise UnauthorizedUserError(
                f"User {user_found.username} is not the owner of this habit."
            )

        return habit_found
