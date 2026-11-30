import csv
import sys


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


if __name__ == "__main__":
    if sys.argv[1] == "subscribers":
        subscribers = read_subscribers("data/subscribers.csv")
        print(f"Total subscribers: {count_subscribers(subscribers)}")
        for group, count in count_by_group(subscribers).items():
            print(f"{group}: {count}")
        print(f"Consent: {count_with_consent(subscribers)}")
