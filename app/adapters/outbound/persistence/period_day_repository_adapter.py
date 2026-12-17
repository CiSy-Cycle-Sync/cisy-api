from datetime import date

from sqlalchemy import delete, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.adapters.outbound.persistence.models import PeriodDayModel
from app.domain.models.date_range import DateRange
from app.domain.models.period_day import PeriodDay


class SqlAlchemyPeriodDayRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def find_by_user(self, user_id: str, date_range: DateRange) -> list[PeriodDay]:
        stmt = select(PeriodDayModel.day).where(PeriodDayModel.user_id == user_id)
        if date_range.start is not None:
            stmt = stmt.where(PeriodDayModel.day >= date_range.start)
        if date_range.end is not None:
            stmt = stmt.where(PeriodDayModel.day <= date_range.end)
        stmt = stmt.order_by(PeriodDayModel.day)

        days = await self._session.scalars(stmt)
        return [PeriodDay(user_id=user_id, day=day) for day in days]

    async def save(self, period_day: PeriodDay) -> None:
        stmt = (
            insert(PeriodDayModel)
            .values(user_id=period_day.user_id, day=period_day.day)
            .on_conflict_do_nothing()
        )
        await self._session.execute(stmt)
        await self._session.commit()

    async def delete(self, user_id: str, day: date) -> None:
        stmt = delete(PeriodDayModel).where(
            PeriodDayModel.user_id == user_id,
            PeriodDayModel.day == day,
        )
        await self._session.execute(stmt)
        await self._session.commit()
