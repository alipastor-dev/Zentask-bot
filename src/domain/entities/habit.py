from dataclasses import dataclass, field
from datetime import datetime, UTC
from src.domain.entities.constants import Category, Frequency
from src.domain.exceptions.habit_exceptions import InvalidHabitDataError





@dataclass
class Habit():
    """
    Core domain entity representing a habit to be tracked.

    this classes handle the basic information of a habit and validates that
    the required fields are not empty upon initialization

    Attributes:
    name: The name of the habit
    frequency: how often the habit should be performed (ex: daily, weekly, monthly)
    id_habit: Unique identifier for the habit.
    user_id: User identifier that owned the habit.
    description: Small description of the habit, like what is the meaning of the habit
    category: The classification of the habit. Defaults to None.
    created_at: automatic stamp of when the habits was created
    """
    name: str
    frequency: Frequency
    id_habit: int | None
    user_id: int
    description: str
    category: Category | None
    created_at: datetime = field(default_factory=lambda: datetime.now(UTC))

    def __post_init__(self):
        """Validates habit data after dataclass initialization."""
        self._validate_not_empty()

    def _validate_not_empty(self) -> None:
        """Checks that mandatory string fields are not just whitespace.

        Note:
            This is a private helper method called by __post_init__.
        """
        if not self.name.strip():
            raise InvalidHabitDataError("The name field cannot be empty.")
        if not self.description.strip():
            raise InvalidHabitDataError("The description field cannot be empty.")
