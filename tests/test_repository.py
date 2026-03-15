"""Tests for the transaction repository."""
from datetime import date
from pathlib import Path

import pytest

from expense_tracker.db import init_db
from expense_tracker.models import Transaction
from expense_tracker.repository import (
    add_transaction, list_transactions, get_transaction, delete_transaction,
)


@pytest.fixture
def db(tmp_path: Path) -> Path:
    path = tmp_path / "test.db"
    init_db(path)
    return path


def test_add_and_get(db: Path):
    txn = Transaction(date=date(2026, 1, 15), amount=-25.0, category="food", description="lunch")
    txn_id = add_transaction(txn, db_path=db)
    fetched = get_transaction(txn_id, db_path=db)
    assert fetched is not None
    assert fetched.amount == -25.0
    assert fetched.category == "food"


def test_list_filter_by_category(db: Path):
    add_transaction(Transaction(date=date(2026, 1, 1), amount=-10, category="food"), db_path=db)
    add_transaction(Transaction(date=date(2026, 1, 2), amount=-20, category="transport"), db_path=db)
    add_transaction(Transaction(date=date(2026, 1, 3), amount=-15, category="food"), db_path=db)

    food = list_transactions(db_path=db, category="food")
    assert len(food) == 2


def test_list_filter_by_date_range(db: Path):
    add_transaction(Transaction(date=date(2026, 1, 1), amount=-10, category="food"), db_path=db)
    add_transaction(Transaction(date=date(2026, 2, 1), amount=-20, category="food"), db_path=db)
    add_transaction(Transaction(date=date(2026, 3, 1), amount=-30, category="food"), db_path=db)

    results = list_transactions(
        db_path=db,
        start_date=date(2026, 1, 15),
        end_date=date(2026, 2, 15),
    )
    assert len(results) == 1
    assert results[0].amount == -20


def test_delete(db: Path):
    txn_id = add_transaction(
        Transaction(date=date(2026, 1, 1), amount=-10, category="food"),
        db_path=db,
    )
    assert delete_transaction(txn_id, db_path=db) is True
    assert get_transaction(txn_id, db_path=db) is None
    assert delete_transaction(99999, db_path=db) is False
