"""CSV export."""
import csv
from pathlib import Path

from .repository import list_transactions


def export_csv(output_path: Path) -> int:
    """Export all transactions to a CSV file. Returns count exported."""
    txns = list_transactions()
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "date", "amount", "category", "description"])
        for t in txns:
            writer.writerow([t.id, t.date.isoformat(), t.amount, t.category, t.description or ""])
    return len(txns)
