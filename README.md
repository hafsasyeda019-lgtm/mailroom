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



## Author

Syeda Hafsa
