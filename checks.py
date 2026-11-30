from mailroom import count_by_group, count_subscribers, count_with_consent, read_subscribers

subscribers = read_subscribers("data/subscribers.csv")

assert count_subscribers(subscribers) == 24
assert count_by_group(subscribers)["tea-curious"] == 8
assert count_by_group(subscribers)["gift-buyers"] == 8
assert count_by_group(subscribers)["daily-drinkers"] == 8
assert count_with_consent(subscribers) == 24
