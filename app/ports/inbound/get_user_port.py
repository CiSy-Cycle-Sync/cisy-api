from typing import Protocol

from app.domain.models.user import User


class GetUserPort(Protocol):
    async def execute(self, user_id: str) -> User: ...