# Expense Tracker (SQLite CLI)

A command-line Python application for tracking personal expenses, backed by a local SQLite database (`expenses.db`). Built as part of **Week 3: Save to SQLite and Handle Errors** (SkillMe Internship).

## Features
- **SQLite Storage:** Persists all expenses safely in `expenses.db` using Python's built-in `sqlite3` module and parameterized queries (`?` placeholders).
- **Duplicate Prevention:** Uses a `UNIQUE` constraint on `(date, category, amount, description)` with `INSERT OR IGNORE` so re-importing the same CSV skips duplicates cleanly.
- **CSV Import:** Reuses data-cleaning and validation logic to import expenses from CSV files with a summary of added, duplicate, and invalid rows.
- **Monthly Filtering:** View all-time category totals or filter by a specific month (`YYYY-MM`).
- **Friendly Error Handling:** Catches missing files, bad column headers, invalid amounts, and database errors to print clean one-line messages instead of raw tracebacks.

## Project Structure
```text
├── db.py           # SQLite connection, table creation, and SQL query helpers
├── tracker.py      # ExpenseTracker class and CSV import/cleaning logic
├── main.py         # argparse CLI entry point and error handling
├── data/
│   └── expenses.csv
└── README.md
