from datetime import date
from typing import Protocol

from app.domain.models.date_range import DateRange
from app.domain.models.period_day import PeriodDay


class PeriodDayRepositoryPort(Protocol):
    async def find_by_user(self, user_id: str, date_range: DateRange) -> list[PeriodDay]:
        """Sorted by day, ascending."""
        ...

    async def save(self, period_day: PeriodDay) -> None:
        """Saving an existing day changes nothing."""
        ...

    async def delete(self, user_id: str, day: date) -> None:
        """Deleting a missing day is not an error."""
        ...
