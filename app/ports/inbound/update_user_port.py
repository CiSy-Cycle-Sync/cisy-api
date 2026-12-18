from typing import Protocol

from app.application.dtos.update_user_dto import UpdateUserDto
from app.domain.models.user import User


class UpdateUserPort(Protocol):
    async def execute(self, dto: UpdateUserDto) -> User: ...