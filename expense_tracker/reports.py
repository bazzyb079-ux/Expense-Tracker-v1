"""Monthly summary reports."""
from collections import defaultdict
from datetime import date
from pathlib import Path
from typing import Dict

from .db import get_connection, DEFAULT_DB_PATH


def monthly_summary(year: int, month: int, db_path: Path = DEFAULT_DB_PATH) -> Dict[str, float]:
    """Return a dict mapping category -> total spent for the given month."""
    start = date(year, month, 1).isoformat()
    if month == 12:
        end = date(year + 1, 1, 1).isoformat()
    else:
        end = date(year, month + 1, 1).isoformat()

    totals: Dict[str, float] = defaultdict(float)
    with get_connection(db_path) as conn:
        rows = conn.execute(
            "SELECT category, SUM(amount) AS total FROM transactions "
            "WHERE date >= ? AND date < ? GROUP BY category",
            (start, end),
        ).fetchall()
        for r in rows:
            totals[r["category"]] = r["total"]
    return dict(totals)


def format_summary(totals: Dict[str, float]) -> str:
    if not totals:
        return "No transactions for this period."
    lines = ["Category         Total"]
    lines.append("-" * 30)
    for cat, total in sorted(totals.items(), key=lambda x: x[1]):
        lines.append(f"{cat:<15}  {total:>10.2f}")
    grand = sum(totals.values())
    lines.append("-" * 30)
    lines.append(f"{'TOTAL':<15}  {grand:>10.2f}")
    return "\n".join(lines)
