from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession


class SqlAlchemyDatabaseHealthAdapter:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def is_reachable(self) -> bool:
        try:
            await self._session.execute(text("SELECT 1"))
        except (SQLAlchemyError, OSError):
            return False
        return True