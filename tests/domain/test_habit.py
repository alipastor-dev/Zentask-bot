import pytest
from src.domain.exceptions import HabitAlreadyExistError, \
    InvalidHabitDataError, HabitNotFoundError
from src.domain.entities import Habit, Category


def test_habit_creation_success():
    """
    Validates if the creation of the habit was success
    """
    # Arrange
    name = "Read 10 books"
    freq = "Yearly"
    id_habit = 1233
    user_id = 25189
    description = "Improve my prose"
    category = Category.SPORTS

    # act
    habit = Habit(
        name=name,
        frequency=freq,
        id_habit=id_habit,
        user_id=user_id,
        description=description,
        category=category
    )
    # Assert
    assert habit.name == name
    assert habit.frequency == freq
    assert habit.id_habit == id_habit
    assert habit.user_id == user_id
    assert habit.description == description
    assert habit.category == category


def test_habit_creation_empty_name_raises_error():

    """
    Validates that the system avoid creating habits with empty name field
    """
    # Arrange
    name = ""
    freq = "monthly"
    id_habit = 1233
    user_id = 25189
    description = "Improve my prose"
    category = Category.SPORTS

    # act
    with pytest.raises(InvalidHabitDataError, match="The name field cannot be empty."):
        
        habit = Habit(
                    name=name,
                    frequency=freq,
                    id_habit=id_habit,
                    user_id=user_id,
                    description=description,
                    category=category)


def test_habit_creation_whitespace_name_raises_error():
    """
    Validates that the system avoid creating habits with a space in the name field

    """
# Arrange
    name = " "
    freq = "monthly"
    id_habit = 1233
    user_id = 25189
    description = "Improve my prose"
    category = Category.SPORTS

    # act
    with pytest.raises(InvalidHabitDataError, match="The name field cannot be empty."):
        habit = Habit(
                    name=name,
                    frequency=freq,
                    id_habit=id_habit,
                    user_id=user_id,
                    description=description,
                    category=category)
