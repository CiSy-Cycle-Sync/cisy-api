from abc import ABC, abstractmethod

from app.application.dtos.create_user_dto import CreateUserDto
from app.domain.models.user import User


class CreateUserPort(ABC):
    @abstractmethod
    async def execute(self, dto: CreateUserDto) -> User: ...