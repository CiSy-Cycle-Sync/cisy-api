from datetime import date

from app.ports.inbound.remove_period_day_port import RemovePeriodDayPort
from app.ports.outbound.period_day_repository_port import PeriodDayRepositoryPort


class RemovePeriodDayUseCase(RemovePeriodDayPort):
    def __init__(self, repository: PeriodDayRepositoryPort) -> None:
        self._repository = repository

    async def execute(self, user_id: str, day: date) -> None:
        await self._repository.delete(user_id, day)
