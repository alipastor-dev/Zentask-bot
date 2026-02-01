from abc import ABC, abstractmethod
from src.domain.entities.user import User


class UserRepository(ABC):
    """
    Abstract interface for user persistence and retrieval.
    """
    @abstractmethod
    def save_user(self, user: User) -> User:
        pass

    @abstractmethod
    def get_by_id(self, user_id: int) -> User | None:
        pass
    
    @abstractmethod
    def get_by_telegram_id(self, telegram_id: int) -> User | None:
        pass
