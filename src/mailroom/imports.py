import csv
from collections.abc import Mapping
from datetime import date

from pydantic import ValidationError

from .subscriber import Subscriber


def normalize_group(value: str) -> str:
    return " ".join(value.strip().lower().split()).replace(" ", "-")


REQUIRED_COLUMNS = [
    "first_name",
    "last_name",
    "email",
    "group",
    "joined_on",
    "consent",
]


class ImportInputError(Exception):
    pass


def check_meaning(subscriber: Subscriber, run_date: date | None) -> tuple[str, str] | None:
    email = str(subscriber.email)
    if not (email.endswith("@example.com") or email.endswith("@resend.dev")):
        return "email", "email domain is not allowed"
    if run_date is not None and subscriber.joined_on > run_date:
        return "joined_on", "joined_on is in the future"
    return None


def field_for_error(error: Mapping[str, object]) -> str:
    loc = error.get("loc")
    if isinstance(loc, tuple) and loc:
        return str(loc[0])
    return "row"


def import_signups(
    path: str, run_date: date | None = None, strict: bool = False
) -> tuple[list[Subscriber], list[str]]:
    try:
        file = open(path, encoding="utf-8", newline="")
    except FileNotFoundError as error:
        raise ImportInputError(f"File not found: {path}") from error

    accepted = []
    problems = []
    with file:
        reader = csv.DictReader(file)
        fieldnames = reader.fieldnames
        if fieldnames is None or any(column not in fieldnames for column in REQUIRED_COLUMNS):
            raise ImportInputError("Missing required columns in CSV file.")
        for row_number, row in enumerate(reader, start=2):
            data = dict(row)
            data["group"] = normalize_group(data.get("group", ""))
            try:
                subscriber = Subscriber.model_validate(data)
            except ValidationError as error:
                first = error.errors()[0]
                problems.append(f"row {row_number}, {field_for_error(first)}: {first['msg']}")
                if strict:
                    return accepted, problems
                continue
            meaning = check_meaning(subscriber, run_date)
            if meaning is not None:
                field, reason = meaning
                problems.append(f"row {row_number}, {field}: {reason}")
                if strict:
                    return accepted, problems
            else:
                accepted.append(subscriber)
    return accepted, problems
