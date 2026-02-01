from abc import ABC, abstractmethod
from src.domain.entities.habit import Habit


class HabitRepository(ABC):
    """
    Abstract interface for habit persistence and retrieval.
    """
    @abstractmethod
    def save_habit(self, habit: Habit) -> Habit:
        pass

    @abstractmethod
    def get_by_id(self, habit_id: int) -> Habit | None:
        pass

    @abstractmethod
    def get_all_by_user(self, user_id: int) -> list[Habit]:
        pass
