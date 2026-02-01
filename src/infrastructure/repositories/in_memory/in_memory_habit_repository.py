from src.domain.repositories.habit_repository import HabitRepository
from src.domain.entities.habit import Habit


class InMemoryHabitRepository(HabitRepository):
    def __init__(self) -> None:
        self._habits: dict[int, Habit] = {}
        super().__init__()

    def save_habit(self, habit: Habit) -> Habit:
        if habit.id_habit is None:
            habit.id_habit = (len(self._habits) + 1)

        self._habits[habit.id_habit] = habit

        return habit

    def get_by_id(self, habit_id: int) -> Habit | None:
        if habit_id is None:
            return
        habit = self._habits.get(habit_id)
        return habit

    def get_all_by_user(self, user_id: int) -> list[Habit]:

        if user_id is None:
            return []
        return [habit for habit in self._habits.values()
                if habit.user_id == user_id]
