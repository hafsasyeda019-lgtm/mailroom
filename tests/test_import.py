from mailroom.imports import import_signups


def test_import_accepts_maria_kofi_sara_tom_ines():
    accepted, rejected = import_signups("data/new-signups.csv")
    names = [subscriber.first_name for subscriber in accepted]
    assert names == ["Maria", "Kofi", "Sara", "Tom", "Ines"]


def test_import_rejects_omar_lena_hana():
    accepted, rejected = import_signups("data/new-signups.csv")
    names = [row["first_name"] for row, reason in rejected]
    assert names == ["Omar", "Lena", "Hana"]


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
