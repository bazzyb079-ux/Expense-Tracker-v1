# Expense Tracker

A simple but capable command-line personal expense tracker, backed by SQLite.

## Features

- Add, list, and delete transactions
- Categorize expenses with optional monthly budgets
- Filter by category and date range
- Monthly summary reports
- CSV import and export
- Budget alerts when spending exceeds 80% of category budget

## Installation

```bash
pip install -e .
```

## Usage

Initialize the database:

```bash
expense init
```

Add a transaction (negative amount = expense):

```bash
expense add -25.50 food --description "lunch"
expense add 2000 salary --date 2026-03-01
```

List recent transactions:

```bash
expense list
expense list --category food --start 2026-01-01
```

Delete a transaction:

```bash
expense delete 42
```

## Project structure

```
expense_tracker/
  db.py            # SQLite schema and connection
  models.py        # Transaction and Category dataclasses
  repository.py    # CRUD operations
  categories.py    # Category management
  reports.py       # Monthly summaries
  budget.py        # Budget tracking and alerts
  csv_import.py    # CSV import
  csv_export.py    # CSV export
  cli.py           # Command-line interface
tests/
  test_repository.py
  test_reports.py
```

## Running tests

```bash
pytest tests/
```

## License

MIT
