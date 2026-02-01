from src.domain.repositories.user_repository import UserRepository
from src.domain.entities.user import User


class InMemoryUserRepository(UserRepository):
    def __init__(self) -> None:
        self._users: dict[int, User] = {}
        super().__init__()

    def save_user(self, user: User) -> User:
        if user.user_id is None:
            user.user_id = (len(self._users) + 1)

        self._users[user.user_id] = user

        return user

    def get_by_id(self, user_id: int) -> User | None:
        if user_id is None:
            return
        user = self._users.get(user_id)
        return user

    def get_by_telegram_id(self, telegram_id: int) -> User | None:
        if telegram_id is None:
            return
        for user in self._users.values():
            if user.telegram_id == telegram_id:
                return user
        return
