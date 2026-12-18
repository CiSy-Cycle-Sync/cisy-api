from fastapi import Depends, Header, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.adapters.outbound.clock.system_clock import SystemClock
from app.adapters.outbound.persistence.database import get_session
from app.adapters.outbound.persistence.user_repository_adapter import (
    SqlAlchemyUserRepository,
)
from app.application.use_cases.create_user_use_case import CreateUserUseCase
from app.application.use_cases.get_user_use_case import GetUserUseCase
from app.application.use_cases.update_user_use_case import UpdateUserUseCase
from app.config.constants import USER_ID_HEADER
from app.ports.inbound.create_user_port import CreateUserPort
from app.ports.inbound.get_user_port import GetUserPort
from app.ports.inbound.update_user_port import UpdateUserPort


# Placeholder until Clerk: later read the user from "Authorization: Bearer <token>".
def get_current_user_id(
    user_id: str | None = Header(default=None, alias=USER_ID_HEADER),
) -> str:
    if not user_id:
        raise HTTPException(status_code=401, detail=f"Missing {USER_ID_HEADER} header")
    return user_id


def get_create_user_use_case(
    session: AsyncSession = Depends(get_session),
) -> CreateUserPort:
    return CreateUserUseCase(SqlAlchemyUserRepository(session), SystemClock())


def get_get_user_use_case(
    session: AsyncSession = Depends(get_session),
) -> GetUserPort:
    return GetUserUseCase(SqlAlchemyUserRepository(session))


def get_update_user_use_case(
    session: AsyncSession = Depends(get_session),
) -> UpdateUserPort:
    return UpdateUserUseCase(SqlAlchemyUserRepository(session))