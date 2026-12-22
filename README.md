# Python Expense Tracker (Week 2)

A command-line expense tracking application built in Python for **Week 2: Classes, Modules and Clean Data** of my SkillMe Python internship. This update refactors the Week 1 script into object-oriented classes and separate modules, adds data cleaning for messy CSV files, and supports persistent adding, searching, and JSON report exports.

## Features

- **Object-Oriented Design:** Uses `Expense` and `ExpenseTracker` classes to organize data and logic cleanly.
- **Modular Structure:** Splits responsibilities across `tracker.py`, `storage.py`, and `main.py`.
- **Clean Data Loading:** Safely skips blank or invalid rows (e.g., empty amounts or text like `abc`), normalizes category names (`.strip().title()`), and reports how many rows were skipped.
- **Add Expenses:** Validates user input and appends new expenses directly to `expenses.csv` so data persists across restarts.
- **Case-Insensitive Search:** Searches expense descriptions by keyword regardless of capitalization.
- **JSON Report Export:** Exports category-wise expense totals to `report.json`.

## Project Structure

```text
├── main.py          # Command-line menu loop
├── tracker.py       # Expense and ExpenseTracker classes
├── storage.py       # CSV loading/saving and JSON export logic
├── expenses.csv     # Expense records (includes messy test rows)
├── report.json      # Generated category totals report
└── README.md        # Project documentation
