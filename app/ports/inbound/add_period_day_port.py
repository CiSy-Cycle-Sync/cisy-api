from datetime import date
from typing import Protocol


class AddPeriodDayPort(Protocol):
    async def execute(self, user_id: str, day: date) -> None:
        ...
