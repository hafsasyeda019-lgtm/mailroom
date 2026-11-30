from datetime import date, timedelta


def next_send_date(run_date: date) -> date:
    if run_date.month == 12:
        year, month = run_date.year + 1, 1
    else:
        year, month = run_date.year, run_date.month + 1
    first = date(year, month, 1)
    return first + timedelta(days=(7 - first.weekday()) % 7)
