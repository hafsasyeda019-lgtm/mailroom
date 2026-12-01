from datetime import date

import pytest

from mailroom.imports import ImportInputError, import_signups


def test_import_accepts_maria_kofi_ines():
    accepted, rejected = import_signups("data/new-signups.csv", date(2026, 11, 20))
    names = [subscriber.first_name for subscriber in accepted]
    assert names == ["Maria", "Kofi", "Ines"]


def test_import_rejects_omar_lena_hana_sara_tom():
    accepted, problems = import_signups("data/new-signups.csv", date(2026, 11, 20))
    assert len(problems) == 5
    assert problems[0].startswith("row 3, email:")
    assert problems[1].startswith("row 4, consent:")
    assert problems[2].startswith("row 6, joined_on:")
    assert problems[3].startswith("row 7, email:")
    assert problems[4].startswith("row 8, joined_on:")


def test_rejected_rows_have_reasons():
    accepted, problems = import_signups("data/new-signups.csv", date(2026, 11, 20))
    assert all(problem for problem in problems)


def test_gift_buyers_with_spaces_is_normalized():
    path = "C:/Users/hafsa/AppData/Local/Temp/opencode/mailroom-gift-buyers.csv"
    with open(path, "w", encoding="utf-8", newline="") as file:
        file.write("first_name,last_name,email,group,joined_on,consent\n")
        file.write("Kofi,Mensah,kofi.mensah@example.com,Gift Buyers,2026-11-05,waitlist form\n")
    accepted, problems = import_signups(path)
    assert [s.first_name for s in accepted] == ["Kofi"]
    assert problems == []


def test_gift_customers_still_rejected():
    path = "C:/Users/hafsa/AppData/Local/Temp/opencode/mailroom-gift-customers.csv"
    with open(path, "w", encoding="utf-8", newline="") as file:
        file.write("first_name,last_name,email,group,joined_on,consent\n")
        file.write("Kofi,Mensah,kofi.mensah@example.com,Gift Customers,2026-11-05,waitlist form\n")
    accepted, problems = import_signups(path)
    assert accepted == []
    assert problems[0].startswith("row 2, group:")


def test_import_with_run_date_accepts_only_ours_and_not_future():
    accepted, problems = import_signups("data/new-signups.csv", date(2026, 11, 20))
    assert [subscriber.first_name for subscriber in accepted] == ["Maria", "Kofi", "Ines"]
    assert len(problems) == 5
    assert any("row 7, email:" in problem for problem in problems)
    assert any("row 8, joined_on:" in problem for problem in problems)


def test_strict_stops_at_first_problem():
    accepted, problems = import_signups("data/new-signups.csv", date(2026, 11, 20), strict=True)
    assert [subscriber.first_name for subscriber in accepted] == ["Maria"]
    assert len(problems) == 1
    assert problems[0].startswith("row 3, email:")


def test_import_missing_file_raises_input_error():
    with pytest.raises(ImportInputError, match="File not found: data/missing.csv"):
        import_signups("data/missing.csv", date(2026, 11, 20))


def test_import_wrong_columns_raises_input_error(tmp_path):
    path = tmp_path / "wrong-columns.csv"
    path.write_text("first_name,last_name,email\nA,B,a@example.com\n", encoding="utf-8")
    with pytest.raises(ImportInputError, match="Missing required columns in CSV file."):
        import_signups(str(path), date(2026, 11, 20))
