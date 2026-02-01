class HabitTrackerException(Exception):
    """
    Base class for all domain-specific exceptions in the Habit Tracker.
    """
    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(self.message)
