from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.adapters.outbound.persistence.database import get_session
from app.adapters.outbound.persistence.period_day_repository_adapter import (
    SqlAlchemyPeriodDayRepository,
)
from app.application.use_cases.add_period_day_use_case import AddPeriodDayUseCase
from app.application.use_cases.list_period_days_use_case import ListPeriodDaysUseCase
from app.application.use_cases.remove_period_day_use_case import RemovePeriodDayUseCase
from app.ports.inbound.add_period_day_port import AddPeriodDayPort
from app.ports.inbound.list_period_days_port import ListPeriodDaysPort
from app.ports.inbound.remove_period_day_port import RemovePeriodDayPort


def get_list_period_days_use_case(
    session: AsyncSession = Depends(get_session),
) -> ListPeriodDaysPort:
    return ListPeriodDaysUseCase(SqlAlchemyPeriodDayRepository(session))


def get_add_period_day_use_case(
    session: AsyncSession = Depends(get_session),
) -> AddPeriodDayPort:
    return AddPeriodDayUseCase(SqlAlchemyPeriodDayRepository(session))


def get_remove_period_day_use_case(
    session: AsyncSession = Depends(get_session),
) -> RemovePeriodDayPort:
    return RemovePeriodDayUseCase(SqlAlchemyPeriodDayRepository(session))
