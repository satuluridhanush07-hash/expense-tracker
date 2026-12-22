from tracker import Expense, ExpenseTracker
from storage import load_expenses, append_expense, export_report

def main():
    tracker = ExpenseTracker()
    loaded, skipped = load_expenses("expenses.csv")
    tracker.expenses = loaded

    print(f"Loaded {len(loaded)} expenses. Skipped {skipped} invalid/blank rows.")

    while True:
        print("\n=== Expense Tracker Menu ===")
        print("1. View all expenses")
        print("2. View totals by category")
        print("3. Add expense")
        print("4. Search expenses")
        print("5. Export report (report.json)")
        print("6. Quit")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            tracker.view_all()

        elif choice == "2":
            totals = tracker.total_by_category()
            print("\n--- Category Totals ---")
            for cat, total in totals.items():
                print(f"{cat}: ₹{total:.2f}")

        elif choice == "3":
            date = input("Date (YYYY-MM-DD): ").strip()
            category = input("Category: ").strip()
            description = input("Description: ").strip()
            amount_str = input("Amount: ").strip()
            try:
                expense = Expense(date, category, description, amount_str)
                tracker.add_expense(expense)
                append_expense(expense, "expenses.csv")
                print("Expense added and saved!")
            except ValueError:
                print("Invalid amount. Please enter a valid number.")

        elif choice == "4":
            keyword = input("Enter keyword to search description: ")
            matches = tracker.search_by_description(keyword)
            if matches:
                print(f"\nFound {len(matches)} match(es):")
                for m in matches:
                    print(m)
            else:
                print("No matching expenses found.")

        elif choice == "5":
            totals = tracker.total_by_category()
            export_report(totals, "report.json")
            print("Report exported successfully to report.json!")

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid option. Please choose 1-6.")

if __name__ == "__main__":
    main()
