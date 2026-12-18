import datetime as dt

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class CycleStatsResponse(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)

    last_period_start: dt.date | None
    average_cycle_length: int | None
    average_period_length: int | None
    cycle_count: int
    period_count: int
