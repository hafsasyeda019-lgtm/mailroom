# Mailroom

Mailroom is a Python command-line application for managing newsletter subscribers and checking newsletter content before it is ready to use.

## Overview

The project provides a simple workflow for handling subscriber data, validating new signups, reviewing newsletter issues, and calculating the next scheduled send date.

## Features

- Import subscriber signups from CSV files
- Validate email addresses and subscriber information
- Check required fields and consent information
- Organize subscribers into groups
- View subscriber counts and consent statistics
- Filter subscribers by signup date
- Validate newsletter issue content
- Check subject lines, preview text, greeting, links, and footer requirements
- Calculate the next scheduled send date

## Tech Stack

- Python 3.12+
- Pydantic
- Email Validator
- pytest
- uv

## Project Structure

```text
mailroom/
├── data/
├── docs/
├── issues/
├── notes/
├── src/
│   └── mailroom/
├── tests/
├── pyproject.toml
├── uv.lock
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.12 or later
- uv

### Installation

Clone the repository:

```bash
git clone https://github.com/hafsasyeda019-lgtm/mailroom.git
cd mailroom
```

Install the project dependencies:

```bash
uv sync
```

## Usage

Mailroom provides the following commands.

### View subscriber information

```bash
uv run mailroom subscribers
```

### Filter recent subscribers

```bash
uv run mailroom subscribers --since-days 30
```

You can also filter subscribers from a specific date:

```bash
uv run mailroom subscribers --since 2026-10-01
```

### Import new signups

```bash
uv run mailroom import path/to/signups.csv
```

Use strict mode to stop at the first invalid record:

```bash
uv run mailroom import path/to/signups.csv --strict
```

### Check a newsletter issue

```bash
uv run mailroom check path/to/issue.md
```

### Calculate the next send date

```bash
uv run mailroom next-send
```

## Running Tests

Run the test suite with:

```bash
uv run pytest
```

## Author

Syeda Hafsa
