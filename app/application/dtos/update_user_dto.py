from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class UpdateUserDto:
    user_id: str
    fullname: str
    birthdate: date
    country: str