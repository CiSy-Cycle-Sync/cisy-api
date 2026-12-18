from typing import Protocol

from app.application.dtos.create_user_dto import CreateUserDto
from app.domain.models.user import User


class CreateUserPort(Protocol):
    async def execute(self, dto: CreateUserDto) -> User: ...