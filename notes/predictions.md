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
