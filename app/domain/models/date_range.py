from dataclasses import dataclass
from datetime import date

from app.domain.exceptions.date_range_exceptions import InvalidDateRangeError


@dataclass(frozen=True)
class DateRange:
    """Inclusive range. None means open on that side."""

    start: date | None = None
    end: date | None = None

    def __post_init__(self) -> None:
        if self.start is not None and self.end is not None and self.start > self.end:
            raise InvalidDateRangeError(f"'from' ({self.start}) is after 'to' ({self.end})")
