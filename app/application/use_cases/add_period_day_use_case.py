from datetime import date

from app.domain.models.period_day import PeriodDay
from app.ports.inbound.add_period_day_port import AddPeriodDayPort
from app.ports.outbound.period_day_repository_port import PeriodDayRepositoryPort


class AddPeriodDayUseCase(AddPeriodDayPort):
    def __init__(self, repository: PeriodDayRepositoryPort) -> None:
        self._repository = repository

    async def execute(self, user_id: str, day: date) -> None:
        await self._repository.save(PeriodDay(user_id=user_id, day=day))
