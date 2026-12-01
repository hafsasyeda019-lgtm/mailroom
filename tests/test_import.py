from datetime import date

from mailroom.imports import import_signups


def test_import_accepts_maria_kofi_ines():
    accepted, rejected = import_signups("data/new-signups.csv", date(2026, 11, 20))
    names = [subscriber.first_name for subscriber in accepted]
    assert names == ["Maria", "Kofi", "Ines"]


def test_import_rejects_omar_lena_hana_sara_tom():
    accepted, rejected = import_signups("data/new-signups.csv", date(2026, 11, 20))
    names = [row["first_name"] for row, reason in rejected]
    assert names == ["Omar", "Lena", "Hana", "Sara", "Tom"]


def test_rejected_rows_have_reasons():
    accepted, rejected = import_signups("data/new-signups.csv")
    assert all(reason for row, reason in rejected)


def test_gift_buyers_with_spaces_is_normalized():
    path = "C:/Users/hafsa/AppData/Local/Temp/opencode/mailroom-gift-buyers.csv"
    with open(path, "w", encoding="utf-8", newline="") as file:
        file.write("first_name,last_name,email,group,joined_on,consent\n")
        file.write("Kofi,Mensah,kofi.mensah@example.com,Gift Buyers,2026-11-05,waitlist form\n")
    accepted, rejected = import_signups(path)
    assert [s.first_name for s in accepted] == ["Kofi"]
    assert rejected == []


def test_gift_customers_still_rejected():
    path = "C:/Users/hafsa/AppData/Local/Temp/opencode/mailroom-gift-customers.csv"
    with open(path, "w", encoding="utf-8", newline="") as file:
        file.write("first_name,last_name,email,group,joined_on,consent\n")
        file.write("Kofi,Mensah,kofi.mensah@example.com,Gift Customers,2026-11-05,waitlist form\n")
    accepted, rejected = import_signups(path)
    assert accepted == []
    assert rejected[0][0]["first_name"] == "Kofi"


def test_import_with_run_date_accepts_only_ours_and_not_future():
    accepted, rejected = import_signups("data/new-signups.csv", date(2026, 11, 20))
    assert [subscriber.first_name for subscriber in accepted] == ["Maria", "Kofi", "Ines"]
    reasons = {row["first_name"]: reason for row, reason in rejected}
    assert set(reasons) == {"Omar", "Lena", "Hana", "Sara", "Tom"}
    assert "example.com" in reasons["Sara"] or "resend.dev" in reasons["Sara"]
    assert "future" in reasons["Tom"]
