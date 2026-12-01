import csv
from datetime import date

from pydantic import ValidationError

from .subscriber import Subscriber


def normalize_group(value: str) -> str:
    return " ".join(value.strip().lower().split()).replace(" ", "-")


def check_meaning(subscriber: Subscriber, run_date: date | None) -> list[str]:
    problems = []
    email = str(subscriber.email)
    if not (email.endswith("@example.com") or email.endswith("@resend.dev")):
        problems.append("email domain must be @example.com or @resend.dev")
    if run_date is not None and subscriber.joined_on > run_date:
        problems.append("joined_on is in the future")
    return problems


def import_signups(
    path: str, run_date: date | None = None
) -> tuple[list[Subscriber], list[tuple[dict[str, str], str]]]:
    accepted = []
    rejected = []
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            data = dict(row)
            data["group"] = normalize_group(data["group"])
            try:
                subscriber = Subscriber.model_validate(data)
            except ValidationError as error:
                reason = error.errors()[0]["msg"]
                rejected.append((row, reason))
                continue
            problems = check_meaning(subscriber, run_date)
            if problems:
                rejected.append((row, problems[0]))
            else:
                accepted.append(subscriber)
    return accepted, rejected
