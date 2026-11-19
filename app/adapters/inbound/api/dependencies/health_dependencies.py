from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.use_cases.check_health_use_case import CheckHealthUseCase
from app.ports.inbound.check_health_port import CheckHealthPort
from app.adapters.outbound.persistence.database_health_adapter import SqlAlchemyDatabaseHealthAdapter
from app.adapters.outbound.persistence.database import get_session  


def get_check_health_use_case(session: AsyncSession = Depends(get_session)) -> CheckHealthPort:
    adapter = SqlAlchemyDatabaseHealthAdapter(session)
    return CheckHealthUseCase(adapter)