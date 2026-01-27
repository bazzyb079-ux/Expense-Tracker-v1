"""Transaction repository — CRUD operations."""
from datetime import date as date_type
from pathlib import Path
from typing import List, Optional

from .db import get_connection, DEFAULT_DB_PATH
from .models import Transaction


def add_transaction(txn: Transaction, db_path: Path = DEFAULT_DB_PATH) -> int:
    """Insert a transaction; return the new row id."""
    with get_connection(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO transactions (date, amount, category, description) VALUES (?, ?, ?, ?)",
            (txn.date.isoformat(), txn.amount, txn.category, txn.description),
        )
        return cur.lastrowid


def get_transaction(txn_id: int, db_path: Path = DEFAULT_DB_PATH) -> Optional[Transaction]:
    with get_connection(db_path) as conn:
        row = conn.execute("SELECT * FROM transactions WHERE id = ?", (txn_id,)).fetchone()
        if row is None:
            return None
        return _row_to_transaction(row)


def list_transactions(db_path: Path = DEFAULT_DB_PATH) -> List[Transaction]:
    with get_connection(db_path) as conn:
        rows = conn.execute("SELECT * FROM transactions ORDER BY date DESC").fetchall()
        return [_row_to_transaction(r) for r in rows]


def delete_transaction(txn_id: int, db_path: Path = DEFAULT_DB_PATH) -> bool:
    with get_connection(db_path) as conn:
        cur = conn.execute("DELETE FROM transactions WHERE id = ?", (txn_id,))
        return cur.rowcount > 0


def _row_to_transaction(row) -> Transaction:
    return Transaction(
        id=row["id"],
        date=date_type.fromisoformat(row["date"]),
        amount=row["amount"],
        category=row["category"],
        description=row["description"],
    )
