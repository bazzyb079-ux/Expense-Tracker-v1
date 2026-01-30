"""Command-line interface."""
import argparse

from .db import init_db


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="expense", description="Personal expense tracker.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("init", help="Initialize the database.")
    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()

    if args.command == "init":
        init_db()
        print("Database initialized.")


if __name__ == "__main__":
    main()
