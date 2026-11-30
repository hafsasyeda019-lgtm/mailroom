from datetime import date

from mailroom.dates import next_send_date
from mailroom.subscribers import (
    count_by_group,
    count_subscribers,
    count_with_consent,
    read_subscribers,
    subscribers_since,
    subscribers_since_date,
)

SUBSCRIBERS = read_subscribers("data/subscribers.csv")


def test_total_subscribers_is_24():
    assert count_subscribers(SUBSCRIBERS) == 24


def test_tea_curious_count_is_8():
    assert count_by_group(SUBSCRIBERS)["tea-curious"] == 8


def test_gift_buyers_count_is_8():
    assert count_by_group(SUBSCRIBERS)["gift-buyers"] == 8


def test_daily_drinkers_count_is_8():
    assert count_by_group(SUBSCRIBERS)["daily-drinkers"] == 8


def test_consent_count_is_24():
    assert count_with_consent(SUBSCRIBERS) == 24


def test_recent_subscribers_count_is_7():
    assert len(subscribers_since(SUBSCRIBERS, 30, date(2026, 11, 20))) == 7


def test_recent_subscribers_include_2026_10_21():
    recent = subscribers_since(SUBSCRIBERS, 30, date(2026, 11, 20))
    assert any(subscriber.joined_on == date(2026, 10, 21) for subscriber in recent)


def test_next_send_after_2026_11_20():
    assert next_send_date(date(2026, 11, 20)) == date(2026, 12, 7)


def test_next_send_after_2026_12_07():
    assert next_send_date(date(2026, 12, 7)) == date(2027, 1, 4)


def test_exact_since_2026_10_01():
    assert len(subscribers_since_date(SUBSCRIBERS, date(2026, 10, 1))) == 12


def test_text_run_date_is_converted_with_fromisoformat():
    recent = subscribers_since(SUBSCRIBERS, 30, date.fromisoformat("2026-11-20"))
    assert len(recent) == 7
