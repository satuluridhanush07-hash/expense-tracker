# Expense Tracker (CLI + Flask Web Dashboard)

A local Python expense tracking application built with **SQLite**, **Flask**, and **pytest**. It supports both command-line CSV imports/reporting and a browser-based web dashboard for viewing totals, filtering by month, and adding new expenses.

---

## Features
- **SQLite Storage (`db.py`):** Stores expenses locally in `expenses.db` with duplicate protection.
- **Web Dashboard (`app.py`):**
  - `/` — Displays total amount spent and a category-wise totals table.
  - `/expenses` — Lists all expenses, supports filtering by month (`?month=YYYY-MM`), and provides an **Add Expense** form with amount validation.
- **Automated Tests (`test_app.py`):** 4 `pytest` unit tests using `tmp_path` for isolated, throwaway SQLite databases.
- **CLI Support (`main.py`):** Import expenses from CSV files and manage records from the terminal.

---

## Project Structure
```text
expense-tracker/
├── app.py               # Flask web application and routes
├── db.py                # SQLite database helper functions
├── main.py              # CLI commands (import, add, summary)
├── test_app.py          # Automated pytest suite
├── requirements.txt     # Python dependencies (Flask, pytest)
├── templates/
│   ├── index.html       # Dashboard template
│   └── expenses.html    # Expenses list, filter, and form template
└── README.md