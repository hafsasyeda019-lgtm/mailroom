import csv
import sys
from datetime import date, timedelta


def check_subject(issue_text):
    problems = []
    subject = None
    subject_line = 1
    for number, line in enumerate(issue_text.splitlines(), start=1):
        if line.startswith("Subject:"):
            subject = line[len("Subject:"):].strip()
            subject_line = number
            break
    if subject is None:
        problems.append(f"subject is missing (line {subject_line})")
    elif subject == "":
        problems.append(f"subject is empty (line {subject_line})")
    elif len(subject) > 50:
        problems.append(f"subject is too long (line {subject_line})")
    return problems


def check_issue(issue_text):
    problems = []
    problems.extend(check_subject(issue_text))
    numbered_lines = list(enumerate(issue_text.splitlines(), start=1))
    lines = [line.strip() for line in issue_text.strip().splitlines()]

    preview = None
    preview_line = 1
    for number, line in numbered_lines:
        if line.startswith("Preview:"):
            preview = line[len("Preview:"):].strip()
            preview_line = number
            break
    if preview is None:
        problems.append(f"preview is missing (line {preview_line})")
    elif len(preview) > 90:
        problems.append(f"preview is too long (line {preview_line})")

    if "{{first_name}}" not in issue_text:
        problems.append("greeting is missing (line 1)")

    link_lines = [
        number
        for number, line in numbered_lines
        if "](https://" in line or "](http://" in line
    ]
    if len(link_lines) != 1:
        link_line = link_lines[0] if link_lines else 1
        problems.append(f"issue needs exactly one link (line {link_line})")

    if not (
        len(lines) >= 2
        and lines[-2].startswith("You're getting this because")
        and "Unsubscribe: {{unsubscribe_url}}" in lines[-1]
    ):
        problems.append(f"footer is missing (line {len(numbered_lines)})")
    return problems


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


def next_send_date(run_date):
    if run_date.month == 12:
        year, month = run_date.year + 1, 1
    else:
        year, month = run_date.year, run_date.month + 1
    first = date(year, month, 1)
    return first + timedelta(days=(7 - first.weekday()) % 7)


def parse_args(args):
    command = args[0]
    run_date = date.today()
    since_days = None
    since_date = None
    for index in range(1, len(args)):
        if args[index] == "--run-date":
            run_date = date.fromisoformat(args[index + 1])
        elif args[index] == "--since-days":
            since_days = int(args[index + 1])
        elif args[index] == "--since":
            since_date = date.fromisoformat(args[index + 1])
    return command, run_date, since_days, since_date


if __name__ == "__main__":
    command, run_date, since_days, since_date = parse_args(sys.argv[1:])
    if command == "subscribers":
        subscribers = read_subscribers("data/subscribers.csv")
        if since_days is not None:
            subscribers = subscribers_since(subscribers, since_days, run_date)
        elif since_date is not None:
            subscribers = subscribers_since_date(subscribers, since_date)
        print(f"Total subscribers: {count_subscribers(subscribers)}")
        for group, count in count_by_group(subscribers).items():
            print(f"{group}: {count}")
        print(f"Consent: {count_with_consent(subscribers)}")
    elif command == "check":
        with open(sys.argv[2], encoding="utf-8") as file:
            issue_text = file.read()
        problems = check_issue(issue_text)
        if problems:
            for problem in problems:
                print(problem)
            raise SystemExit(1)
        print("OK")
    elif command == "next-send":
        print(next_send_date(run_date))
