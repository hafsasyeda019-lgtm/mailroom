from datetime import date

from mailroom import (
    count_by_group,
    count_subscribers,
    count_with_consent,
    next_send_date,
    read_subscribers,
    subscribers_since,
    subscribers_since_date,
)

subscribers = read_subscribers("data/subscribers.csv")

assert count_subscribers(subscribers) == 24
assert count_by_group(subscribers)["tea-curious"] == 8
assert count_by_group(subscribers)["gift-buyers"] == 8
assert count_by_group(subscribers)["daily-drinkers"] == 8
assert count_with_consent(subscribers) == 24

recent = subscribers_since(subscribers, 30, date(2026, 11, 20))
assert len(recent) == 7
assert any(subscriber["joined_on"] == "2026-10-21" for subscriber in recent)
assert next_send_date(date(2026, 11, 20)) == date(2026, 12, 7)
assert next_send_date(date(2026, 12, 7)) == date(2027, 1, 4)
assert len(subscribers_since_date(subscribers, date(2026, 10, 1))) == 12
