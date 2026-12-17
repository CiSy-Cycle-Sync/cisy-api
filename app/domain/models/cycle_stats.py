from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class CycleStats:
    last_period_start: date | None
    average_cycle_length: int | None
    average_period_length: int | None
    cycle_count: int
    """Number of cycle lengths the average is based on."""
    period_count: int
    """Number of completed menstruations the average is based on."""
