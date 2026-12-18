from abc import ABC, abstractmethod

from app.domain.models.user import User


class UserRepositoryPort(ABC):
    @abstractmethod
    async def save(self, user: User) -> None: ...

    @abstractmethod
    async def get_by_id(self, user_id: str) -> User | None: ...

    @abstractmethod
    async def update(self, user: User) -> None: ...