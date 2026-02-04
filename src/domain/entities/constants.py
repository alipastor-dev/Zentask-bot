from enum import Enum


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


class Frequency(Enum):
    """Defines how often a habit should be tracked.

    Attributes:
        DAILY: Every day.
        WEEKLY: Once every seven days.
        MONTHLY: Once a month.
        CUSTOM: Specific days defined by the user.
    """
    DAILY = "Daily"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"
    CUSTOM = "Custom"
