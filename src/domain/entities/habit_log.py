from dataclasses import dataclass
from datetime import datetime, UTC
from src.domain.exceptions.habit_exceptions import InvalidHabitDataError
from src.domain.exceptions.log_exceptions import InvalidLengthNoteError



@dataclass
class HabitLog():
    """
    Entity representing a single execution of a habit.
    Tracks completion time and optional progress notes."""

    id_habit: int
    finished: bool
    id_log: int | None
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
        
        # Checks if the note length is within the 100-character limit.
        if self.note and len(self.note) > 100:
            raise InvalidLengthNoteError(
                f"Note exceeds maximum length of 100 characters "
                f"(provided: {len(self.note)} characters)."
            )