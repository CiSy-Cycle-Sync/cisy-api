from datetime import date

from app.application.dtos.cycle_stats_dto import CycleStatsDto
from app.domain.models.date_range import DateRange
from app.domain.services.cycle_stats_calculator import calculate_cycle_stats
from app.ports.inbound.get_cycle_stats_port import GetCycleStatsPort
from app.ports.outbound.period_day_repository_port import PeriodDayRepositoryPort


class GetCycleStatsUseCase(GetCycleStatsPort):
    def __init__(self, repository: PeriodDayRepositoryPort) -> None:
        self._repository = repository

    async def execute(self, user_id: str, today: date, cycles: int | None) -> CycleStatsDto:
        days = await self._repository.find_by_user(user_id, DateRange(end=today))
        stats = calculate_cycle_stats((d.day for d in days), today, cycles)
        return CycleStatsDto(
            last_period_start=stats.last_period_start,
            average_cycle_length=stats.average_cycle_length,
            average_period_length=stats.average_period_length,
            cycle_count=stats.cycle_count,
            period_count=stats.period_count,
        )
