from src.domain.exceptions.habit_tracker_exception import HabitTrackerException


class HabitAlreadyExistError(HabitTrackerException):
    """Raised when a habit with the same name already exists for the user."""
    pass


class HabitNotFoundError(HabitTrackerException):
    """Raised when a specific habit ID cannot be found in the repository."""
    pass


class InvalidHabitDataError(HabitTrackerException):
    """
    Raised when habit attributes (name, frequency, date) fail domain validation rules.
    """
    pass