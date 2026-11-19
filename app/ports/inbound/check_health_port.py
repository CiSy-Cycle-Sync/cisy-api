from typing import Protocol

from app.application.dtos.health_dto import HealthDto


class CheckHealthPort(Protocol):
    async def execute(self) -> HealthDto: 
        ...