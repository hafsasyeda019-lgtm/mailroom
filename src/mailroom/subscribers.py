import csv
from datetime import date, timedelta


def read_subscribers(path: str) -> list[dict[str, str]]:
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def count_subscribers(subscribers: list[dict[str, str]]) -> int:
    return len(subscribers)


def count_by_group(subscribers: list[dict[str, str]]) -> dict[str, int]:
    groups = {"tea-curious": 0, "gift-buyers": 0, "daily-drinkers": 0}
    for subscriber in subscribers:
        groups[subscriber["group"]] += 1
    return groups


def count_with_consent(subscribers: list[dict[str, str]]) -> int:
    count = 0
    for subscriber in subscribers:
        if subscriber["consent"] != "":
            count += 1
    return count


def subscribers_since(
    subscribers: list[dict[str, str]], days: int, run_date: date
) -> list[dict[str, str]]:
    since = run_date - timedelta(days=days)
    recent = []
    for subscriber in subscribers:
        if date.fromisoformat(subscriber["joined_on"]) >= since:
            recent.append(subscriber)
    return recent


def subscribers_since_date(
    subscribers: list[dict[str, str]], since_date: date
) -> list[dict[str, str]]:
    exact = []
    for subscriber in subscribers:
        if date.fromisoformat(subscriber["joined_on"]) >= since_date:
            exact.append(subscriber)
    return exact
