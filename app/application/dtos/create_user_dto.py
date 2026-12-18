from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class CreateUserDto:
    user_id: str
    fullname: str
    birthdate: date
    country: str