import datetime as dt

from pydantic import BaseModel


class PeriodDayResponse(BaseModel):
    date: dt.date
