from dataclasses import dataclass
from datetime import date, datetime, timezone

@dataclass(frozen=True)
class User:
    id: str
    fullname: str
    birthdate: date
    country: str
    created_at: datetime.now(timezone.utc)
