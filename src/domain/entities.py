from dataclasses import dataclass, field
from datetime import datetime, UTC
from enum import Enum
from src.domain.exceptions import InvalidHabitDataError


class Category(Enum):
    """
    Enumeration for habit classifications.

    Attributes:
        SPORTS: Physical activities and exercise.
        HEALTH: Medical, nutritional, or wellness-related habits.
        STUDY: Learning and academic progress.
        LEISURE: Hobbies and free time management.
        OTHER: Any habit that doesn't fit in the main categories.
    """
    SPORTS = "Sports"
    HEALTH = "Health"
    STUDY = "Study"
    LEISURE = "Leisure"
    OTHER = "Other"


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
    frequency: str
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
        if not self.frequency.strip():
            raise InvalidHabitDataError("The frequency field cannot be empty.")
        if not self.description.strip():
            raise InvalidHabitDataError("The description field cannot be empty.")


@dataclass
class HabitLog():
    id_habit: int
    note: str | None
    completed_at: datetime

    def __post_init__(self):
        """Validates habit date after dataclass initialization."""
        self._validate_date()

    def _validate_date(self) -> None:
        """
        Checks if the completed habit date is not a future date.
        """
        # Ensure the datetime is timezone-aware; default to UTC if it's naive.
        self.completed_at = self.completed_at.replace(tzinfo=UTC) if self.completed_at.tzinfo is None \
            else self.completed_at.astimezone(UTC)

        # Prevent logging habit completions in the future to maintain data integrity.
        if self.completed_at > datetime.now(UTC):
            raise InvalidHabitDataError("The end date must not be a future date.")