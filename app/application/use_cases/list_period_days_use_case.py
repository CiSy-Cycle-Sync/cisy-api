from datetime import date

from app.application.dtos.period_day_dto import PeriodDayDto
from app.domain.models.date_range import DateRange
from app.ports.inbound.list_period_days_port import ListPeriodDaysPort
from app.ports.outbound.period_day_repository_port import PeriodDayRepositoryPort


class ListPeriodDaysUseCase(ListPeriodDaysPort):
    def __init__(self, repository: PeriodDayRepositoryPort) -> None:
        self._repository = repository

    async def execute(
        self, user_id: str, start: date | None, end: date | None
    ) -> list[PeriodDayDto]:
        date_range = DateRange(start=start, end=end)
        days = await self._repository.find_by_user(user_id, date_range)
        return [PeriodDayDto(day=d.day) for d in days]
