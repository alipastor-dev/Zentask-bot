import pytest
from src.domain.entities.habit import Habit
from src.domain.exceptions.habit_exceptions import InvalidHabitDataError
from src.domain.entities.constants import Frequency, Category

"""Behavioral tests for habit entity
Follows the Arrange-Act-Assert pattern to validate business logic."""


def test_habit_creation_success():
    """
    Validates if the creation of the habit was success
    """
    # Arrange
    data = {"name": "Read Python Book",
            "user_id": 1,
            "frequency": Frequency.DAILY,
            "id_habit": 1,
            "category": Category.STUDY,
            "description": "Reading to improve my knowledge"}

    # act
    habit = Habit(
        user_id=data["user_id"],
        name=data["name"],
        id_habit=data["id_habit"],
        description=data["description"],
        frequency=data["frequency"],
        category=data["category"]
    )
    # Assert
    assert habit.name == data["name"] 
    assert habit.frequency == data["frequency"]
    assert habit.id_habit == data["id_habit"]
    assert habit.user_id == data["user_id"]
    assert habit.description == data["description"]
    assert habit.category == data["category"]


def test_habit_creation_empty_name_raises_error():

    """
    Validates that the system avoid creating habits with empty name field
    """
    # Arrange
    data = {"name": "",
            "user_id": 2341,
            "id_habit": 1234,
            "frequency": Frequency.DAILY,
            "category": Category.STUDY,
            "description": "Reading to improve my knowledge"}

    # act
    with pytest.raises(InvalidHabitDataError, match="The name field cannot be empty."):
        
        habit = Habit(
                user_id=data["user_id"],
                name=data["name"],
                id_habit=data["id_habit"],
                description=data["description"],
                frequency=data["frequency"],
                category=data["category"])


def test_habit_creation_whitespace_name_raises_error():
    """
    Validates that the system avoid creating habits with a space in the name field

    """
# Arrange
    data = {"name": " ",
            "user_id": 1,
            "id_habit": 1234,
            "frequency": Frequency.DAILY,
            "category": Category.STUDY,
            "description": "Reading to improve my knowledge"}

    # act
    with pytest.raises(InvalidHabitDataError, match="The name field cannot be empty."):
        habit = Habit(
                user_id=data["user_id"],
                name=data["name"],
                id_habit=data["id_habit"],
                description=data["description"],
                frequency=data["frequency"],
                category=data["category"])