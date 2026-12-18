import datetime as dt

from pydantic import BaseModel, Field


class CreateUserRequest(BaseModel):
    fullname: str = Field(min_length=1, max_length=255)
    birthdate: dt.date
    country: str = Field(pattern=r"^[A-Z]{2}$")


class UpdateUserRequest(BaseModel):
    fullname: str = Field(min_length=1, max_length=255)
    birthdate: dt.date
    country: str = Field(pattern=r"^[A-Z]{2}$")


class UserResponse(BaseModel):
    id: str
    fullname: str
    birthdate: dt.date
    country: str
    created_at: dt.datetime