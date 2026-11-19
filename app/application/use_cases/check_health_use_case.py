from app.application.dtos.health_dto import HealthDto
from app.ports.inbound.check_health_port import CheckHealthPort
from app.ports.outbound.database_health_port import DatabaseHealthPort


class CheckHealthUseCase(CheckHealthPort):
    def __init__(self, database: DatabaseHealthPort) -> None:
        self._database = database

    async def execute(self) -> HealthDto:
        reachable = await self._database.is_reachable()
        return HealthDto(database_reachable=reachable)