import csv
from datetime import date, timedelta

from .subscriber import Subscriber, SubscriberRecord


def read_subscribers(path: str) -> list[SubscriberRecord]:
    subscribers = []
    with open(path, encoding="utf-8", newline="") as file:
        for row in csv.DictReader(file):
            subscribers.append(
                SubscriberRecord(
                    row["first_name"],
                    row["last_name"],
                    row["email"],
                    row["group"],
                    date.fromisoformat(row["joined_on"]),
                    row["consent"],
                )
            )
    return subscribers


def count_subscribers(subscribers: list[SubscriberRecord]) -> int:
    return len(subscribers)


def count_by_group(subscribers: list[SubscriberRecord]) -> dict[str, int]:
    groups = {"tea-curious": 0, "gift-buyers": 0, "daily-drinkers": 0}
    for subscriber in subscribers:
        groups[subscriber.group] += 1
    return groups


def count_with_consent(subscribers: list[SubscriberRecord]) -> int:
    count = 0
    for subscriber in subscribers:
        if subscriber.consent != "":
            count += 1
    return count


def subscribers_since(
    subscribers: list[SubscriberRecord], days: int, run_date: date
) -> list[SubscriberRecord]:
    since = run_date - timedelta(days=days)
    recent = []
    for subscriber in subscribers:
        if subscriber.joined_on >= since:
            recent.append(subscriber)
    return recent


def subscribers_since_date(
    subscribers: list[SubscriberRecord], since_date: date
) -> list[SubscriberRecord]:
    exact = []
    for subscriber in subscribers:
        if subscriber.joined_on >= since_date:
            exact.append(subscriber)
    return exact
