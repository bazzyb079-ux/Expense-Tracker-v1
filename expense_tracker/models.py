"""Data models."""
from dataclasses import dataclass, field
from datetime import date
from typing import Optional


@dataclass
class Transaction:
    """Represents a single financial transaction."""
    date: date
    amount: float
    category: str
    description: Optional[str] = None
    id: Optional[int] = None

    def is_expense(self) -> bool:
        return self.amount < 0

    def is_income(self) -> bool:
        return self.amount > 0


@dataclass
class Category:
    """Represents a spending category."""
    name: str
    monthly_budget: float = 0.0
