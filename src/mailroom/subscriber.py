from dataclasses import dataclass
from datetime import date
from typing import Literal

from pydantic import BaseModel, EmailStr, field_validator


@dataclass
class SubscriberRecord:
    first_name: str
    last_name: str
    email: str
    group: str
    joined_on: date
    consent: str

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"


class Subscriber(BaseModel):
    first_name: str
    last_name: str
    email: EmailStr
    group: Literal["tea-curious", "gift-buyers", "daily-drinkers"]
    joined_on: date
    consent: str

    @field_validator("consent")
    @classmethod
    def consent_not_empty(cls, value: str) -> str:
        if value == "":
            raise ValueError("consent is empty")
        return value
