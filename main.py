import argparse
import sqlite3
import sys
from tracker import ExpenseTracker


def build_parser():
    parser = argparse.ArgumentParser(description="Expense Tracker (SQLite CLI)")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # import command
    import_parser = subparsers.add_parser("import", help="Import expenses from a CSV file")
    import_parser.add_argument("path", help="Path to the CSV file (e.g., data/expenses.csv)")

    # add command
    add_parser = subparsers.add_parser("add", help="Add a single expense")
    add_parser.add_argument("--date", required=True, help="Date (YYYY-MM-DD)")
    add_parser.add_argument("--category", required=True, help="Category (e.g., Food)")
    add_parser.add_argument("--amount", required=True, help="Amount (positive number)")
    add_parser.add_argument("--description", default="", help="Optional description")

    # summary command
    summary_parser = subparsers.add_parser("summary", help="Show totals by category")
    summary_parser.add_argument(
        "--month", help="Filter by month (YYYY-MM, e.g., 2025-03)"
    )

    return parser


def main():
    parser = build_parser()
    args = parser.parse_args()
    tracker = ExpenseTracker()

    try:
        if args.command == "import":
            result = tracker.import_csv(args.path)
            print(
                f"Import complete: {result['imported']} added, "
                f"{result['skipped']} duplicates skipped, "
                f"{result['invalid']} invalid rows skipped."
            )

        elif args.command == "add":
            added = tracker.add(args.date, args.category, args.amount, args.description)
            if added:
                print("Expense added.")
            else:
                print("Duplicate expense skipped (already exists).")

        elif args.command == "summary":
            totals = tracker.summary(month=args.month)
            if not totals:
                msg = f"No expenses found for {args.month}." if args.month else "No expenses found."
                print(msg)
                return

            title = f"Summary for {args.month}" if args.month else "Summary (All Time)"
            print(f"\n{title}")
            print("-" * 30)
            grand_total = 0.0
            for category, total in totals:
                print(f"{category:<20} {total:>8.2f}")
                grand_total += total
            print("-" * 30)
            print(f"{'Total':<20} {grand_total:>8.2f}\n")

    except FileNotFoundError:
        print(f"Error: File not found: {args.path}")
        sys.exit(1)
    except KeyError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except ValueError as e:
        print(f"Error: Invalid value - {e}")
        sys.exit(1)
    except sqlite3.Error as e:
        print(f"Database error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()