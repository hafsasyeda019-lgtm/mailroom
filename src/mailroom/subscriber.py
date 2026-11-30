from dataclasses import dataclass
from datetime import date


@dataclass
class Subscriber:
    first_name: str
    last_name: str
    email: str
    group: str
    joined_on: date
    consent: str

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"
