from abc import ABC, abstractmethod

from app.domain.models.user import User


class GetUserPort(ABC):
    @abstractmethod
    async def execute(self, user_id: str) -> User: ...