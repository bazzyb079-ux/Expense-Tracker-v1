"""Category management."""
from pathlib import Path
from typing import List

from .db import get_connection, DEFAULT_DB_PATH
from .models import Category


def add_category(name: str, monthly_budget: float = 0.0, db_path: Path = DEFAULT_DB_PATH) -> None:
    with get_connection(db_path) as conn:
        conn.execute(
            "INSERT OR REPLACE INTO categories (name, monthly_budget) VALUES (?, ?)",
            (name, monthly_budget),
        )


def list_categories(db_path: Path = DEFAULT_DB_PATH) -> List[Category]:
    with get_connection(db_path) as conn:
        rows = conn.execute("SELECT * FROM categories ORDER BY name").fetchall()
        return [Category(name=r["name"], monthly_budget=r["monthly_budget"]) for r in rows]


def get_category(name: str, db_path: Path = DEFAULT_DB_PATH) -> Category:
    with get_connection(db_path) as conn:
        row = conn.execute("SELECT * FROM categories WHERE name = ?", (name,)).fetchone()
        if row is None:
            return Category(name=name, monthly_budget=0.0)
        return Category(name=row["name"], monthly_budget=row["monthly_budget"])
