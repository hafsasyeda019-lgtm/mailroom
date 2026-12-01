from datetime import date

from mailroom.issue import read_issue
from mailroom.subscriber import SubscriberRecord


def test_issue_01_has_one_link():
    issue = read_issue("issues/issue-01.md")
    assert issue.links == ["https://kettlebird.example/steep-club"]


def test_personalize_replaces_first_name_only():
    issue = read_issue("issues/issue-01.md")
    personalized = issue.personalize("Ayesha")
    assert "Hi Ayesha," in personalized
    assert "{{first_name}}" not in personalized
    assert "{{unsubscribe_url}}" in personalized


def test_subscriber_full_name():
    subscriber = SubscriberRecord(
        "Ayesha",
        "Khan",
        "ayesha.khan@example.com",
        "tea-curious",
        date(2026, 9, 14),
        "waitlist form",
    )
    assert subscriber.full_name == "Ayesha Khan"
