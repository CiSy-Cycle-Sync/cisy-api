from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Menstruation:
    """Inclusive range of bleeding days. Skipped days inside count toward the length."""

    start: date
    end: date

    @property
    def length(self) -> int:
        return (self.end - self.start).days + 1
