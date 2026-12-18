from dataclasses import replace

from app.application.dtos.update_user_dto import UpdateUserDto
from app.domain.exceptions.user_exceptions import UserNotFoundError
from app.domain.models.user import User
from app.ports.inbound.update_user_port import UpdateUserPort
from app.ports.outbound.user_repository_port import UserRepositoryPort


class UpdateUserUseCase(UpdateUserPort):
    def __init__(self, user_repository: UserRepositoryPort) -> None:
        self._user_repository = user_repository

    async def execute(self, dto: UpdateUserDto) -> User:
        existing = await self._user_repository.get_by_id(dto.user_id)
        if existing is None:
            raise UserNotFoundError(dto.user_id)

        updated = replace(
            existing,
            fullname=dto.fullname.strip(),
            birthdate=dto.birthdate,
            country=dto.country,
        )

        await self._user_repository.update(updated)
        return updated