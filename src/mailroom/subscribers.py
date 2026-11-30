import csv
from datetime import date, timedelta


def read_subscribers(path):
    with open(path, encoding="utf-8", newline="") as file:
        return list(csv.DictReader(file))


def count_subscribers(subscribers):
    return len(subscribers)


def count_by_group(subscribers):
    groups = {"tea-curious": 0, "gift-buyers": 0, "daily-drinkers": 0}
    for subscriber in subscribers:
        groups[subscriber["group"]] += 1
    return groups


def count_with_consent(subscribers):
    count = 0
    for subscriber in subscribers:
        if subscriber["consent"] != "":
            count += 1
    return count


def subscribers_since(subscribers, days, run_date):
    since = run_date - timedelta(days=days)
    recent = []
    for subscriber in subscribers:
        if date.fromisoformat(subscriber["joined_on"]) >= since:
            recent.append(subscriber)
    return recent


def subscribers_since_date(subscribers, since_date):
    exact = []
    for subscriber in subscribers:
        if date.fromisoformat(subscriber["joined_on"]) >= since_date:
            exact.append(subscriber)
    return exact
