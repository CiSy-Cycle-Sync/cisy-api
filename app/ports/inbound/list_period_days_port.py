from datetime import date
from typing import Protocol

from app.application.dtos.period_day_dto import PeriodDayDto


class ListPeriodDaysPort(Protocol):
    async def execute(
        self, user_id: str, start: date | None, end: date | None
    ) -> list[PeriodDayDto]:
        ...
