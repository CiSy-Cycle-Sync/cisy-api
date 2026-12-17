from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.adapters.outbound.persistence.database import get_session
from app.adapters.outbound.persistence.period_day_repository_adapter import (
    SqlAlchemyPeriodDayRepository,
)
from app.application.use_cases.get_cycle_stats_use_case import GetCycleStatsUseCase
from app.ports.inbound.get_cycle_stats_port import GetCycleStatsPort


def get_cycle_stats_use_case(
    session: AsyncSession = Depends(get_session),
) -> GetCycleStatsPort:
    return GetCycleStatsUseCase(SqlAlchemyPeriodDayRepository(session))
