from src.domain.entities.habit import Habit
from src.domain.entities.habit_log import HabitLog
from src.domain.repositories.habit_repository import HabitRepository


class InMemoryHabitRepository(HabitRepository):
    """In-memory implementation of the repository using dictionaries.
        Designed for fast testing and volatile development environments."""
    def __init__(self) -> None:
        self._habits: dict[int, Habit] = {}
        self._logs: dict[int, HabitLog] = {}
        super().__init__()

    def save_habit(self, habit: Habit) -> Habit:
        """Persists the entity and assigns a manual incremental ID if not present."""
        if habit.id_habit is None:
            habit.id_habit = (len(self._habits) + 1)

        self._habits[habit.id_habit] = habit

        return habit
    
    def save_log(self, log: HabitLog) -> HabitLog:
        """Persists the entity and assigns a manual incremental ID if not present."""
        if log.id_log is None:
            log.id_log = (len(self._logs) + 1)

        self._logs[log.id_log] = log

        return log

    def get_by_id(self, habit_id: int) -> Habit | None:
        """Retrieves a specific habit by its unique identifier. Returns None if not found."""
        if habit_id is None:
            return
        habit = self._habits.get(habit_id)
        return habit

    def get_all_by_user(self, user_id: int) -> list[Habit]:
        """Returns all habits belonging to a specific user. Returns an empty list if none exist."""
        if user_id is None:
            return []
        return [habit for habit in self._habits.values()
                if habit.user_id == user_id]
