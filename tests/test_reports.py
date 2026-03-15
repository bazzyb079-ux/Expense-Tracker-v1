"""Tests for monthly summary reports."""
from datetime import date
from pathlib import Path

import pytest

from expense_tracker.db import init_db
from expense_tracker.models import Transaction
from expense_tracker.repository import add_transaction
from expense_tracker.reports import monthly_summary, format_summary


@pytest.fixture
def db(tmp_path: Path) -> Path:
    path = tmp_path / "test.db"
    init_db(path)
    add_transaction(Transaction(date=date(2026, 1, 5), amount=-50, category="food"), db_path=path)
    add_transaction(Transaction(date=date(2026, 1, 10), amount=-30, category="food"), db_path=path)
    add_transaction(Transaction(date=date(2026, 1, 15), amount=-100, category="rent"), db_path=path)
    add_transaction(Transaction(date=date(2026, 2, 1), amount=-20, category="food"), db_path=path)
    return path


def test_monthly_summary_january(db: Path):
    totals = monthly_summary(2026, 1, db_path=db)
    assert totals["food"] == -80
    assert totals["rent"] == -100


def test_monthly_summary_february(db: Path):
    totals = monthly_summary(2026, 2, db_path=db)
    assert totals["food"] == -20
    assert "rent" not in totals


def test_format_summary_empty():
    assert "No transactions" in format_summary({})


def test_format_summary_basic():
    out = format_summary({"food": -80, "rent": -100})
    assert "food" in out
    assert "rent" in out
    assert "TOTAL" in out
