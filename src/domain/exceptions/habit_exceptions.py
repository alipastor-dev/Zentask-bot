from src.domain.exceptions.habit_tracker_exception import HabitTrackerException


class HabitAlreadyExistError(HabitTrackerException):
    """
    Docstring for HabitAlredyExistError
    """
    pass


class HabitNotFoundError(HabitTrackerException):
    """
    Docstring for HabitNotFoundError
    """
    pass


class InvalidHabitDataError(HabitTrackerException):
    """
    Docstring for InvalidHabitDataError
    """
    pass