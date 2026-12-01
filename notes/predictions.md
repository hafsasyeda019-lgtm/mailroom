# Predictions

These are my own answers, written before the run. They are never changed afterwards.

## Step 0 — The base

Already recorded in `notes/PREDICTION.md`: CoffeeMail, for coffee lovers who enjoy learning about different coffee types, brewing tips, and coffee shop updates.

## Step 1 — Count your subscribers

My course level: up to 13.8 (confirmed by me).

- Total subscribers: 24
- tea-curious: 8
- gift-buyers: 8
- daily-drinkers: 8
- Subscribers who gave consent: 20

## Step 2 — Who is new, and when do we send?

My course level: up to 13.9 (confirmed by me).

- Run date used for predictions: 2026-11-20.
- Does someone who joined on 2026-10-21 count in the last 30 days? Yes.
- Subscribers who joined in the last 30 days (hand count): 7.
- First Monday of December 2026: 2026-12-07.
- First Monday of the following month: 2027-01-04.

## Step 3 — The 30th of February

My course level: up to 13.10 (confirmed by me).

- Will Mailroom crash on `2026-02-30`? Yes, because it is not a valid calendar date.
- Predicted last error line: `ValueError: day is out of range for month`.
- Predicted function named: the date-parsing code, `date.fromisoformat()` or our date-parsing function, depending on how the code is written.

## Step 4 — Real tests

My course level: up to 13.11 (confirmed by me).

- Predicted number of tests after moving checks into pytest, one per behavior: 6.

## Step 5 — Is this subject line OK?

My course level: up to 13.11 (already set from Step 4).

My six subject cases and expected answers (True = no problems, False = one problem):

1. `Subject: Fresh tea picks for this week` -> True
2. Original: `Subject: ` + `A` repeated 41 times -> True. After my decision to count only the text after `Subject:`, corrected case: subject text = `A` repeated 50 times -> True.
3. Original: `Subject: ` + `A` repeated 42 times -> False. After my decision to count only the text after `Subject:`, corrected case: subject text = `A` repeated 51 times -> False.
4. `Subject:` -> False
5. `Subject:     ` (only spaces) -> False
6. No `Subject:` line; text is `Hello, welcome to our newsletter!` -> False

My decision: True maps to an empty problem list `[]`; False maps to one problem. Length counts only the subject text after `Subject:`, matching the lab sample.

## Step 6 — Check the whole issue

My course level: up to 13.11 (lab repeats this; no change needed).

Each violated rule counts as one problem. My eight predictions:

| Rule | Case | Expected problems |
| --- | --- | --- |
| Preview ≤90 | Preview text is 60 characters | 0 |
| Preview ≤90 | Preview text is 95 characters | 1 |
| Greeting `{{first_name}}` | `Hello {{first_name}}, welcome!` | 0 |
| Greeting `{{first_name}}` | `Hello everyone, welcome!` | 1 |
| One link | Exactly one HTTPS link | 0 |
| One link | Two HTTPS links | 1 |
| Two-line footer | Complete two-line footer present | 0 |
| Two-line footer | No greeting and no footer | 2 |

Assumption used to write these tests: plain-text `Unsubscribe: {{unsubscribe_url}}` in the footer is not a link; only markdown links count. The lab says an `http://` link also counts as a link.

Step 6 Modify decision: I chose Option 2 for line numbers — `greeting is missing (line 7)`.

Choices I identified as not explicitly written in `docs/email-rules.md`:

- Counting both HTTP and HTTPS Markdown links.
- Treating a plain-text unsubscribe placeholder as valid footer text.
- Choosing the exact wording and format of error messages.
- Deciding how line numbers should appear beside problems.

How to catch assumptions before writing tests:

- Read the requirements carefully.
- Separate written rules from our own interpretations.
- Ask questions when something is unclear.
- Confirm expected behavior before creating tests.

Key lesson: Tests should verify agreed requirements, not silently turn our assumptions into rules.

## Step 7 — How long is an emoji?

My course level: up to 13.12.

My answer before running Python:

- Subject `👍🏽 Thanks for joining` is **21 characters** by Python `len()` (Unicode code points).
- Human-visible grapheme count is **20**.
- The emoji `👍🏽` looks like one character but is two code points: `0x1f44d` and `0x1f3fd`.

Proof run in Python:

```text
21
['0x1f44d', '0x1f3fd']
```

My decision: keep Python `len()` as the rule for subject and preview length. No grapheme-counting library is needed; the rule stays simple and consistent.

Step 7 Modify decision: a subject line with leading spaces before `Subject:` is rejected. The line must start exactly with `Subject:`. This keeps subject formatting consistent and predictable.

## Step 8 — One file per job

My course level: up to 14.1.

My prediction before moving files:

1. Tests that import functions directly from `mailroom.py` will break because their import paths change when functions move into separate modules.
2. Tests that import constants or shared data may need new import paths.
3. Tests that run CLI commands may break because the entry-point location changes.
4. Tests that only check behavior should still pass once their imports are updated.

Main reason: the package structure and module paths are changing, not the actual functionality.

## Step 9 — A date that was really text

My course level: up to 14.2.

Prediction before running the broken test:

- Passing `"2026-11-20"` as the run date will likely cause a **crash**, not just a wrong answer.
- The 30-day function expects a Python `date` object, but a string is passed instead.
- A wrong answer is worse because it can go unnoticed and mislead users; a crash is easier to detect and debug.

Actual error seen:

```text
TypeError: unsupported operand type(s) for -: 'str' and 'datetime.timedelta'
src\mailroom\subscribers.py:30: TypeError
```

Pyright found it before runtime:

```text
tests\test_mailroom.py:58:40 - error: Argument of type "Literal['2026-11-20']" cannot be assigned to parameter "run_date" of type "date" in function "subscribers_since"
  "Literal['2026-11-20']" is not assignable to "date" (reportArgumentType)
1 error, 0 warnings, 0 informations
```

My decision: fix the call, not the type hint. Use `date.fromisoformat("2026-11-20")` to make a real `date` object and keep `run_date: date`.

Step 9 Modify prediction: if a function promised `list[str]` returns `7`, pyright will report a type error like `Type "Literal[7]" is not assignable to return type "list[str]"`, with the line number.

Actual pyright output in the temporary copy:

```text
src\mailroom\checks.py:16:12 - error: Type "Literal[7]" is not assignable to return type "list[str]"
  "Literal[7]" is not assignable to "list[str]" (reportReturnType)
1 error, 0 warnings, 0 informations
```

## Step 10 — A subscriber is a thing

My course level: up to 14.3.

Prediction for `print(subscriber)` after making a `Subscriber` dataclass for Ayesha Khan:

```text
Subscriber(first_name='Ayesha', last_name='Khan', email='ayesha.khan@example.com', group='tea-curious', ...)
```

Reason: a dataclass generates a readable `__repr__()` showing the class name and field names with values.

Predictions about the new class pieces:

- `@dataclass` writes `__init__()`, `__repr__()`, and `__eq__()` for me.
- `self` holds the current object being created or used.
- `@property` lets me write `issue.links` instead of `issue.links()`.
- `personalize("Ayesha")` changes `{{first_name}}` to `Ayesha` and leaves `{{unsubscribe_url}}` unchanged.

Actual `print(subscriber)`:

```text
Subscriber(first_name='Ayesha', last_name='Khan', email='ayesha.khan@example.com', group='tea-curious', joined_on=datetime.date(2026, 9, 14), consent='waitlist form')
```

My prediction was correct in concept: `@dataclass` generated `__repr__()`, showing the class name and every field value.

`links` is a property because it is information about the Issue (`issue.links`, no parentheses). `personalize` is a method because it performs an action needing a name (`issue.personalize("Ayesha")`).

Step 10 Modify prediction: `subscriber.full_name` should be `"Ayesha Khan"` — first name, one space, last name.

## Step 11 — Marketing sent a messy file

My course level: up to 14.4.

Model rules: email looks like an address, group is one of `tea-curious` / `gift-buyers` / `daily-drinkers`, date is real ISO `YYYY-MM-DD`, consent not empty.

My predictions for `data/new-signups.csv` (recorded before running import/tests):

**Accepted:**

- Maria
- Sara
- Tom
- Ines

**Rejected:**

- Omar
- Lena
- Kofi
- Hana

Not verified by running the import command yet.

Actual `uv run mailroom import data/new-signups.csv` result:

```text
accepted: Maria Lopez
accepted: Sara Ali
accepted: Tom Lee
accepted: Ines Costa
rejected: Omar Farooq - value is not a valid email address: An email address must have an @-sign.
rejected: Lena Weber - Value error, consent is empty
rejected: Kofi Mensah - Input should be 'tea-curious', 'gift-buyers' or 'daily-drinkers'
rejected: Hana Sato - Input should be a valid date or datetime, invalid character in year
```

My accepted/rejected predictions matched. Rejected reasons come from Pydantic `ValidationError.errors()[0]["msg"]` (we chose to report the first error message).

Step 11 Modify decision (user confirmed): normalize harmless capitalization and spacing differences in group names before validating; keep allowed group list strict after normalization. Example: `" Gift Buyers "` -> `gift-buyers`. `"Gift Customers"` is still rejected. I explicitly confirmed changing Kofi to accepted and adding the two tests.

## Step 12 — What the model let through

My course level: up to 14.5.

Predictions (recorded before tests/code):

1. Email must use `@example.com` or `@resend.dev`.
   - Can it live inside the Pydantic model? Yes.
   - Why? It is a rule about the email field itself. A Pydantic field validator can check whether the email ends with one of the allowed domains and reject it otherwise.

2. Signup date must not be in the future relative to the run date.
   - Can it live inside the Pydantic model? Yes, but the model needs to know the run date.
   - Why? The model can compare `joined_on` with the supplied run date and reject future dates. Passing the run date in makes validation predictable and testable, instead of secretly depending on today's date.

My prediction: both rules can live in the Pydantic model, as long as the run date is explicitly supplied for the second rule.

Actual result: we implemented them as our own meaning rules in `imports.py` (`check_meaning`), matching the lab's "model checks shape; our own rules check meaning". The run date is passed in. With `--run-date 2026-11-20`: accepted Maria, Kofi, Ines; rejected Sara (non-example/resend domain) and Tom (future joined_on), plus Omar/Lena/Hana for shape/field reasons. User explicitly confirmed updating the two old Step 11 test expectations.

## Step 13 — One bad row, 999 good ones

My course level: up to 14.6.

Predictions (recorded before tests/code):

| Problem | Stop everything | Report and carry on |
| --- | --- | --- |
| No file | Yes | No |
| Wrong columns | Yes | No |
| Bad date in one row | No | Yes |
| Gmail address | No | Yes |
| Issue with two links | No | Yes |

Reason: missing file / wrong columns mean we cannot trust the input shape at all; bad rows or rule violations can be reported with row/field while keeping good rows.

Step 13 expected answers (user confirmed before tests):

1. With Kofi normalization, `import new-signups.csv --run-date 2026-11-20` gives **3 good / 5 problems** (Maria, Kofi, Ines accepted).
2. Problem format: `row 3, email: email domain is not allowed` — include CSV row number (header row 1, first data row 2), field name, short reason, consistent format.
3. Missing file and wrong columns: **one plain sentence, no traceback, exit 2**.
4. `--strict`: stop at the **first problem**, exit **1**. Without `--strict`, report all row problems.
