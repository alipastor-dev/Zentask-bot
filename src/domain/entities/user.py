from dataclasses import dataclass
from src.domain.exceptions.user_exceptions import InvalidUserDataError


@dataclass
class User():
    """Represents a system user, mapping internal domain identity to Telegram identity."""
    username: str
    user_id: int | None
    telegram_id: int

    def __post_init__(self):
        self.validate_data()

    def validate_data(self):
        """Ensures username is not empty or a placeholder."""
        if not self.username.strip() or self.username == ".":
            raise InvalidUserDataError("The username should not be empty or '.'")
