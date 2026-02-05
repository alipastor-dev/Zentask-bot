from src.application.use_cases.get_habit import GetHabit
from src.domain.entities.habit_log import HabitLog
from datetime import datetime, UTC
from src.domain.repositories.habit_repository import HabitRepository


class LogHabitCompletion():
    """
    Use case to record the completion of a habit.
    Leverages GetHabit to ensure the habit exists and belongs to the user.
    """
    def __init__(self, habit_repo: HabitRepository, get_habit_use_case: GetHabit) -> None:
        self.habit_repo = habit_repo
        self.get_habit = get_habit_use_case

    def execute(self, user_id: int, id_habit: int, note: str | None = None) -> HabitLog:
        """
        Orchestrates the logging of a habit execution.

        """
        habit_found = self.get_habit.execute(user_id=user_id, id_habit=id_habit)

        new_log = HabitLog(
            id_habit=habit_found.id_habit,
            finished=True,
            id_log=None,
            note=note,
            completed_at=datetime.now(UTC)
        )

        return self.habit_repo.save_log(new_log)