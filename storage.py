import csv
import json
from tracker import Expense

def load_expenses(filename="expenses.csv"):
    expenses = []
    skipped = 0

    try:
        with open(filename, mode="r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                if not row or not any(row.values()):
                    skipped += 1
                    continue
                try:
                    amount = float(row["amount"].strip())
                    expense = Expense(
                        date=row["date"],
                        category=row["category"],
                        description=row["description"],
                        amount=amount
                    )
                    expenses.append(expense)
                except (ValueError, KeyError, AttributeError):
                    skipped += 1
    except FileNotFoundError:
        pass

    return expenses, skipped


def append_expense(expense, filename="expenses.csv"):
    with open(filename, mode="a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow([expense.date, expense.category, expense.description, f"{expense.amount:.2f}"])


def export_report(totals, filename="report.json"):
    with open(filename, mode="w", encoding="utf-8") as file:
        json.dump(totals, file, indent=4)
