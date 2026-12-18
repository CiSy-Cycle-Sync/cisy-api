from abc import ABC, abstractmethod

from app.application.dtos.update_user_dto import UpdateUserDto
from app.domain.models.user import User


class UpdateUserPort(ABC):
    @abstractmethod
    async def execute(self, dto: UpdateUserDto) -> User: ...