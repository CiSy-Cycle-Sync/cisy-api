from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class PeriodDay:
    user_id: str
    day: date
