import csv

from pydantic import ValidationError

from .subscriber import Subscriber


def normalize_group(value: str) -> str:
    return " ".join(value.strip().lower().split()).replace(" ", "-")


def import_signups(path: str) -> tuple[list[Subscriber], list[tuple[dict[str, str], str]]]:
    accepted = []
    rejected = []
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            data = dict(row)
            data["group"] = normalize_group(data["group"])
            try:
                accepted.append(Subscriber.model_validate(data))
            except ValidationError as error:
                reason = error.errors()[0]["msg"]
                rejected.append((row, reason))
    return accepted, rejected
