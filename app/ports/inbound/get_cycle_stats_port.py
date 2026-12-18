from datetime import date
from typing import Protocol

from app.application.dtos.cycle_stats_dto import CycleStatsDto


class GetCycleStatsPort(Protocol):
    async def execute(self, user_id: str, today: date, cycles: int | None) -> CycleStatsDto:
        ...
