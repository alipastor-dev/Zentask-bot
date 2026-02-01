from dataclasses import dataclass
from src.domain.exceptions.user_exceptions import InvalidUserDataError

@dataclass
class User():
    username: str
    user_id: int
    telegram_id: int

    def __post_init__(self):
        self.validate_data()

    def validate_data(self):
        if not self.username.strip() or self.username == ".":
            raise InvalidUserDataError("The username should not be empty or '.'")
