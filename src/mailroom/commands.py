import sys
from datetime import date

from .checks import check_issue
from .dates import next_send_date
from .imports import ImportInputError, import_signups
from .issue import read_issue
from .subscribers import (
    count_by_group,
    count_subscribers,
    count_with_consent,
    read_subscribers,
    subscribers_since,
    subscribers_since_date,
)


def parse_args(args: list[str]) -> tuple[str, date, int | None, date | None]:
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


def main() -> None:
    strict = "--strict" in sys.argv[1:]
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
        issues = read_issue(sys.argv[2])
        problems = check_issue(issues.text)
        if problems:
            for problem in problems:
                print(problem)
            raise SystemExit(1)
        print("OK")
    elif command == "import":
        try:
            accepted, problems = import_signups(sys.argv[2], run_date, strict=strict)
        except ImportInputError as error:
            print(str(error))
            raise SystemExit(2)
        for subscriber in accepted:
            print(f"accepted: {subscriber.first_name} {subscriber.last_name}")
        for problem in problems:
            print(problem)
        if problems:
            raise SystemExit(1)
    elif command == "next-send":
        print(next_send_date(run_date))
