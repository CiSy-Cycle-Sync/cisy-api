from functools import lru_cache

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from app.adapters.outbound.clock.system_clock import SystemClock
from app.adapters.outbound.persistence.database import get_session
from app.adapters.outbound.persistence.user_repository_adapter import (
    SqlAlchemyUserRepository,
)
from app.application.use_cases.create_user_use_case import CreateUserUseCase
from app.application.use_cases.get_user_use_case import GetUserUseCase
from app.application.use_cases.update_user_use_case import UpdateUserUseCase
from app.config.settings import get_settings
from app.ports.inbound.create_user_port import CreateUserPort
from app.ports.inbound.get_user_port import GetUserPort
from app.ports.inbound.update_user_port import UpdateUserPort

_bearer = HTTPBearer(auto_error=False)


@lru_cache
def _jwks_client() -> jwt.PyJWKClient:
    return jwt.PyJWKClient(get_settings().clerk_jwks_url)


def get_current_user_id(
    credentials: HTTPAuthorizationCredentials | None = Depends(_bearer),
) -> str:
    if credentials is None:
        raise HTTPException(status_code=401, detail="Missing bearer token")

    token = credentials.credentials
    try:
        signing_key = _jwks_client().get_signing_key_from_jwt(token)
        payload = jwt.decode(
            token,
            signing_key.key,
            algorithms=["RS256"],
            issuer=get_settings().clerk_issuer,
            leeway=5,
            options={"require": ["exp", "iat", "sub"]},
        )
    except jwt.PyJWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

    return payload["sub"]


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