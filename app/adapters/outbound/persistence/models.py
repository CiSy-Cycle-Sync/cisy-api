from datetime import date, datetime

from sqlalchemy import CHAR, Date, DateTime, String, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column



class Base(DeclarativeBase):
    pass


class PeriodDayModel(Base):
    __tablename__ = "period_days"

    user_id: Mapped[str] = mapped_column(String(255), primary_key=True)
    day: Mapped[date] = mapped_column(Date, primary_key=True)


class UserModel(Base):
    __tablename__ = "users"

    id: Mapped[str] = mapped_column(String(255), primary_key=True)
    fullname: Mapped[str] = mapped_column(String(255))
    birthdate: Mapped[date] = mapped_column(Date)
    country: Mapped[str] = mapped_column(CHAR(2))
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )