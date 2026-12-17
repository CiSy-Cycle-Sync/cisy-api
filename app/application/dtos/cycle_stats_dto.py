from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class CycleStatsDto:
    last_period_start: date | None
    average_cycle_length: int | None
    average_period_length: int | None
    cycle_count: int
    period_count: int
