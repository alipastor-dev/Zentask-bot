class HabitTrackerException(Exception):
    """
    Docstring for HabitTrackerException
    """
    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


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