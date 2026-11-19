from typing import Protocol


class DatabaseHealthPort(Protocol):
    async def is_reachable(self) -> bool:
        ...