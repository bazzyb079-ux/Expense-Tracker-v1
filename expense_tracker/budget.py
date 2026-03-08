"""Budget tracking and alerts."""
from datetime import date
from pathlib import Path
from typing import List, NamedTuple

from .categories import list_categories
from .reports import monthly_summary
from .db import DEFAULT_DB_PATH


class BudgetAlert(NamedTuple):
    category: str
    spent: float
    budget: float
    percent: float


def check_budgets(year: int, month: int, db_path: Path = DEFAULT_DB_PATH) -> List[BudgetAlert]:
    """Return alerts for categories that have exceeded 80% of their monthly budget."""
    totals = monthly_summary(year, month, db_path=db_path)
    alerts: List[BudgetAlert] = []
    for cat in list_categories(db_path=db_path):
        if cat.monthly_budget <= 0:
            continue
        spent = abs(totals.get(cat.name, 0.0))
        pct = (spent / cat.monthly_budget) * 100
        if pct >= 80:
            alerts.append(BudgetAlert(
                category=cat.name,
                spent=spent,
                budget=cat.monthly_budget,
                percent=pct,
            ))
    return alerts


def current_month_alerts(db_path: Path = DEFAULT_DB_PATH) -> List[BudgetAlert]:
    today = date.today()
    return check_budgets(today.year, today.month, db_path=db_path)
