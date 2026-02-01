from src.domain.exceptions.habit_tracker_exception import HabitTrackerException


class UserNotFoundError(HabitTrackerException):
    """Raised when a requested user does not exist in the system.

    Attributes:
        message: Explanation of why the user was not found.
    """
    pass


class UserAlreadyExistsError(HabitTrackerException):
    """Raised when attempting to register a user ID that is already taken.

    This is common when a user tries to start the bot but is already in the DB.
    """
    pass


class InvalidUserDataError(HabitTrackerException):
    """Raised when user-provided data fails validation.

    Example:
        An ID that is not a 64-bit integer or a malformed username.
    """
    pass


class UnauthorizedUserError(HabitTrackerException):
    """Raised when a user attempts to access data that doesn't belong to them.

    Useful for multi-user security in the application layer.
    """
    pass
