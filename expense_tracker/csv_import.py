"""CSV import."""
import csv
from datetime import date
from pathlib import Path
from typing import List

from .models import Transaction
from .repository import add_transaction


def import_csv(csv_path: Path) -> List[int]:
    """Import transactions from a CSV file.

    Expected columns: date, amount, category, description (optional).
    Returns list of new transaction ids.
    """
    ids: List[int] = []
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            txn = Transaction(
                date=date.fromisoformat(row["date"]),
                amount=float(row["amount"]),
                category=row["category"],
                description=row.get("description") or None,
            )
            ids.append(add_transaction(txn))
    return ids
