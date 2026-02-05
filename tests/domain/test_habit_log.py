import pytest
from datetime import datetime, timedelta, UTC
from src.domain.entities.habit_log import HabitLog
from src.domain.exceptions.habit_exceptions import InvalidHabitDataError

"""Behavioral tests for habitlog entity.
Follows the Arrange-Act-Assert pattern to validate business logic."""


def test_habit_log_future_date_fails():
    """ Validate that completed habit have a valid date"""
    # Arrange

    id_habit = 123
    note = "Give myself a break of work"
    completed_at = (datetime.now(UTC) + timedelta(days=1))

    # Act
    with pytest.raises(InvalidHabitDataError, match="The end date must not be a future date."):

        habitlog = HabitLog(
            finished= True,
            id_log=None,
            id_habit=id_habit,
            note=note,
            completed_at=completed_at
            )
