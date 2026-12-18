from fastapi import APIRouter, Depends, HTTPException

from app.adapters.inbound.api.dependencies.user_dependencies import (
    get_create_user_use_case,
    get_current_user_id,
    get_get_user_use_case,
    get_update_user_use_case,
)
from app.adapters.inbound.api.schemas.user_schemas import (
    CreateUserRequest,
    UpdateUserRequest,
    UserResponse,
)
from app.application.dtos.create_user_dto import CreateUserDto
from app.application.dtos.update_user_dto import UpdateUserDto
from app.domain.exceptions.user_exceptions import (
    UserAlreadyExistsError,
    UserNotFoundError,
)
from app.domain.models.user import User
from app.ports.inbound.create_user_port import CreateUserPort
from app.ports.inbound.get_user_port import GetUserPort
from app.ports.inbound.update_user_port import UpdateUserPort

router = APIRouter(prefix="/users", tags=["users"])


def _to_response(user: User) -> UserResponse:
    return UserResponse(
        id=user.id,
        fullname=user.fullname,
        birthdate=user.birthdate,
        country=user.country,
        created_at=user.created_at,
    )


@router.post("/me", response_model=UserResponse, status_code=201)
async def create_user(
    body: CreateUserRequest,
    user_id: str = Depends(get_current_user_id),
    use_case: CreateUserPort = Depends(get_create_user_use_case),
) -> UserResponse:
    try:
        user = await use_case.execute(
            CreateUserDto(
                user_id=user_id,
                fullname=body.fullname,
                birthdate=body.birthdate,
                country=body.country,
            )
        )
    except UserAlreadyExistsError as error:
        raise HTTPException(status_code=409, detail=str(error))
    return _to_response(user)


@router.get("/me", response_model=UserResponse)
async def get_user(
    user_id: str = Depends(get_current_user_id),
    use_case: GetUserPort = Depends(get_get_user_use_case),
) -> UserResponse:
    try:
        user = await use_case.execute(user_id)
    except UserNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))
    return _to_response(user)


@router.put("/me", response_model=UserResponse)
async def update_user(
    body: UpdateUserRequest,
    user_id: str = Depends(get_current_user_id),
    use_case: UpdateUserPort = Depends(get_update_user_use_case),
) -> UserResponse:
    try:
        user = await use_case.execute(
            UpdateUserDto(
                user_id=user_id,
                fullname=body.fullname,
                birthdate=body.birthdate,
                country=body.country,
            )
        )
    except UserNotFoundError as error:
        raise HTTPException(status_code=404, detail=str(error))
    return _to_response(user)