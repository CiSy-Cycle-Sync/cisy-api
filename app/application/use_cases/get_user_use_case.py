from app.domain.exceptions.user_exceptions import UserNotFoundError
from app.domain.models.user import User
from app.ports.inbound.get_user_port import GetUserPort
from app.ports.outbound.user_repository_port import UserRepositoryPort


class GetUserUseCase(GetUserPort):
    def __init__(self, user_repository: UserRepositoryPort) -> None:
        self._user_repository = user_repository

    async def execute(self, user_id: str) -> User:
        user = await self._user_repository.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError(user_id)
        return user