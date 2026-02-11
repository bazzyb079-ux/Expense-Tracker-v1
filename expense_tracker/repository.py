"""Transaction repository — CRUD with filtering."""
from datetime import date as date_type
from pathlib import Path
from typing import List, Optional

from .db import get_connection, DEFAULT_DB_PATH
from .models import Transaction


def add_transaction(txn: Transaction, db_path: Path = DEFAULT_DB_PATH) -> int:
    with get_connection(db_path) as conn:
        cur = conn.execute(
            "INSERT INTO transactions (date, amount, category, description) VALUES (?, ?, ?, ?)",
            (txn.date.isoformat(), txn.amount, txn.category, txn.description),
        )
        return cur.lastrowid


def get_transaction(txn_id: int, db_path: Path = DEFAULT_DB_PATH) -> Optional[Transaction]:
    with get_connection(db_path) as conn:
        row = conn.execute("SELECT * FROM transactions WHERE id = ?", (txn_id,)).fetchone()
        return _row_to_transaction(row) if row else None


def list_transactions(
    db_path: Path = DEFAULT_DB_PATH,
    category: Optional[str] = None,
    start_date: Optional[date_type] = None,
    end_date: Optional[date_type] = None,
    limit: Optional[int] = None,
) -> List[Transaction]:
    """List transactions with optional filters."""
    query = "SELECT * FROM transactions WHERE 1=1"
    params: list = []

    if category:
        query += " AND category = ?"
        params.append(category)
    if start_date:
        query += " AND date >= ?"
        params.append(start_date.isoformat())
    if end_date:
        query += " AND date <= ?"
        params.append(end_date.isoformat())

    query += " ORDER BY date DESC"
    if limit:
        query += " LIMIT ?"
        params.append(limit)

    with get_connection(db_path) as conn:
        rows = conn.execute(query, params).fetchall()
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
