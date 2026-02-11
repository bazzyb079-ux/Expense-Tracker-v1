"""Command-line interface."""
import argparse
from datetime import date

from .db import init_db
from .models import Transaction
from .repository import add_transaction, list_transactions, delete_transaction


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="expense", description="Personal expense tracker.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("init", help="Initialize the database.")

    add_p = subparsers.add_parser("add", help="Add a new transaction.")
    add_p.add_argument("amount", type=float)
    add_p.add_argument("category")
    add_p.add_argument("--description", "-d", default=None)
    add_p.add_argument("--date", default=None)

    list_p = subparsers.add_parser("list", help="List transactions.")
    list_p.add_argument("--category", "-c", default=None)
    list_p.add_argument("--start", default=None, help="Start date YYYY-MM-DD.")
    list_p.add_argument("--end", default=None, help="End date YYYY-MM-DD.")
    list_p.add_argument("--limit", "-n", type=int, default=20)

    del_p = subparsers.add_parser("delete", help="Delete a transaction by id.")
    del_p.add_argument("id", type=int)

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

    elif args.command == "list":
        start = date.fromisoformat(args.start) if args.start else None
        end = date.fromisoformat(args.end) if args.end else None
        txns = list_transactions(
            category=args.category,
            start_date=start,
            end_date=end,
            limit=args.limit,
        )
        if not txns:
            print("No transactions found.")
            return
        for t in txns:
            sign = "-" if t.amount < 0 else "+"
            desc = t.description or ""
            print(f"#{t.id:>4}  {t.date}  {sign}{abs(t.amount):>9.2f}  {t.category:<15}  {desc}")

    elif args.command == "delete":
        ok = delete_transaction(args.id)
        print("Deleted." if ok else "Not found.")


if __name__ == "__main__":
    main()
