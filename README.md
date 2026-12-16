# Expense Tracker CLI

A Python command-line application that reads expense records from `data/expenses.csv` and prints formatted spending summaries in the terminal.

## Features
- View all recorded expenses
- Calculate total spending and category-wise breakdowns
- Identify the single largest expense
- Menu-driven terminal interface

## Project Structure
- `main.py` — Main CLI program and summary functions
- `data/expenses.csv` — Sample expense dataset (`date,category,description,amount`)

## How to Run
1. Ensure Python 3 is installed on your machine.
2. Open a terminal in the project root folder and run:
   ```bash
   python main.py