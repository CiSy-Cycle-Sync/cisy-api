from app.application.dtos.create_user_dto import CreateUserDto
from app.domain.exceptions.user_exceptions import UserAlreadyExistsError
from app.domain.models.user import User
from app.ports.inbound.create_user_port import CreateUserPort
from app.ports.outbound.user_repository_port import UserRepositoryPort
from app.ports.outbound.clock_port import ClockPort


class CreateUserUseCase(CreateUserPort):
    def __init__(self, user_repository: UserRepositoryPort, clock: ClockPort) -> None:
        self._user_repository = user_repository
        self._clock = clock

    async def execute(self, dto: CreateUserDto) -> User:
        if await self._user_repository.get_by_id(dto.user_id) is not None:
            raise UserAlreadyExistsError(dto.user_id)

        user = User(
            id=dto.user_id,
            fullname=dto.fullname.strip(),
            birthdate=dto.birthdate,
            country=dto.country,
            created_at=self._clock.now(),
        )

        await self._user_repository.save(user)
        return user