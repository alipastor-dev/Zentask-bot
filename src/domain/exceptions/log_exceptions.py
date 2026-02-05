from src.domain.exceptions.habit_tracker_exception import HabitTrackerException


class InvalidLengthNoteError(HabitTrackerException):
    """Raised when the length of a note is greater than 100 chars."""
    pass