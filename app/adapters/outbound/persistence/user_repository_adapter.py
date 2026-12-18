from sqlalchemy import update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.adapters.outbound.persistence.models import UserModel
from app.domain.exceptions.user_exceptions import (
    UserAlreadyExistsError,
    UserNotFoundError,
)
from app.domain.models.user import User


class SqlAlchemyUserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def save(self, user: User) -> None:
        self._session.add(
            UserModel(
                id=user.id,
                fullname=user.fullname,
                birthdate=user.birthdate,
                country=user.country,
                created_at=user.created_at,
            )
        )
        try:
            await self._session.commit()
        except IntegrityError:
            await self._session.rollback()
            raise UserAlreadyExistsError(user.id) from None

    async def get_by_id(self, user_id: str) -> User | None:
        model = await self._session.get(UserModel, user_id)
        return self._to_domain(model) if model else None

    async def update(self, user: User) -> None:
        stmt = (
            update(UserModel)
            .where(UserModel.id == user.id)
            .values(
                fullname=user.fullname,
                birthdate=user.birthdate,
                country=user.country,
            )
        )
        result = await self._session.execute(stmt)
        await self._session.commit()
        if result.rowcount == 0:
            raise UserNotFoundError(user.id)

    @staticmethod
    def _to_domain(model: UserModel) -> User:
        return User(
            id=model.id,
            fullname=model.fullname,
            birthdate=model.birthdate,
            country=model.country.strip(),
            created_at=model.created_at,
        )