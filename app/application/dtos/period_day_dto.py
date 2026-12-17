from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class PeriodDayDto:
    day: date
