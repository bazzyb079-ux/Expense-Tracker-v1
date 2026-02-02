"""Command-line interface."""
import argparse
from datetime import date

from .db import init_db
from .models import Transaction
from .repository import add_transaction


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="expense", description="Personal expense tracker.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("init", help="Initialize the database.")

    add_p = subparsers.add_parser("add", help="Add a new transaction.")
    add_p.add_argument("amount", type=float, help="Amount (negative for expense).")
    add_p.add_argument("category", help="Category name.")
    add_p.add_argument("--description", "-d", default=None)
    add_p.add_argument("--date", default=None, help="YYYY-MM-DD (default: today).")

    return parser


def main():
    args = build_parser().parse_args()

    if args.command == "init":
        init_db()
        print("Database initialized.")
    elif args.command == "add":
        txn_date = date.fromisoformat(args.date) if args.date else date.today()
        txn = Transaction(
            date=txn_date,
            amount=args.amount,
            category=args.category,
            description=args.description,
        )
        txn_id = add_transaction(txn)
        print(f"Added transaction #{txn_id}")


if __name__ == "__main__":
    main()
