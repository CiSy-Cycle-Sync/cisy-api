from typing import Protocol

from app.domain.models.user import User


class UserRepositoryPort(Protocol):
    async def save(self, user: User) -> None: ...

    async def get_by_id(self, user_id: str) -> User | None: ...

    async def update(self, user: User) -> None: ...