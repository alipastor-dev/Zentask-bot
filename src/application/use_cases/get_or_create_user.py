from src.domain.entities.user import User
from src.domain.repositories.user_repository import UserRepository


class GetOrCreateUser():
    """Manages user access flow. Retrieves existing users or triggers new registrations."""

    def __init__(self, user_repo: UserRepository) -> None:
        self.user_repo = user_repo

    def execute(self, telegram_id: int, username: str) -> User:
        # Check if the user is already registered in our system
        existing_user = self.user_repo.get_by_telegram_id(telegram_id)

        if existing_user is None:
            # Register a new user if not found
            new_user = User(username=username,
                            telegram_id=telegram_id,
                            user_id=None)

            return self.user_repo.save_user(new_user)

        return existing_user
