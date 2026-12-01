# Mailroom

A command-line tool for one coffee newsletter. It reads subscribers, checks an issue, and sends it to a practice mail server.

## Project facts

- Newsletter: `coffeemail`
- Audience: Coffee lovers who enjoy learning about different coffee types, brewing tips, and coffee shop updates.
- Source: `notes/PREDICTION.md`

## Project rules

- Use `uv` for everything: `uv run`, `uv add`, `uv sync`, `uv python`.
- Never use a real person's email address. Use only `@example.com` and `@resend.dev` for practice.
- Commit and push after every step.
- Behaviors first: I give the expected answers. Write them as checks, show them failing, then write the code.
- I decide the test cases and their answers. Never change an expected answer to make a test pass.
- Never read today's date inside the logic. Pass the run date in.
- Checks are now pytest tests: one named test per behavior.
- Do not overwrite existing files. Ask before deleting or replacing anything.
- When something breaks, show me the full error before changing anything.
- Subject and preview length count what Python's `len()` counts.
- One module per job; only the commands module prints.
- Every function has type hints; pyright must be clean.
- Pass Subscriber and Issue objects around, never raw rows or raw text.
- Data from outside goes through the model before any code uses it.
- The model checks the shape; our own rules check the meaning.
- Report every problem with its row; no traceback for a user's mistake.

## How I learn

- I am new to Python. I have completed up to 14.6 of https://agentfactory.panaversity.org/building-ai-workers/programming-fundamentals/ and I update this number as I learn.
- Write only with what I have learned.
- If something new would really help, stop and tell me its name in one line. I decide.
- When code uses something new, show me that piece first and ask me to predict what it does. Wait for my answer. Then run it, and explain a line only when I ask.
