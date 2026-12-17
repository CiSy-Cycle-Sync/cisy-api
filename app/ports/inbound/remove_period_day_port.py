from datetime import date
from typing import Protocol


class RemovePeriodDayPort(Protocol):
    async def execute(self, user_id: str, day: date) -> None:
        ...
