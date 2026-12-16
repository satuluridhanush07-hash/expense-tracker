import csv

def load_expenses(path):
    expenses = []
    with open(path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["amount"] = float(row["amount"])
            expenses.append(row)
    return expenses

def total_spent(expenses):
    total = 0.0
    for item in expenses:
        total += item["amount"]
    return total

def totals_by_category(expenses):
    totals = {}
    for item in expenses:
        cat = item["category"]
        totals[cat] = totals.get(cat, 0.0) + item["amount"]
    return totals

def biggest_expense(expenses):
    if not expenses:
        return None

    largest = expenses[0]
    for item in expenses:
        if item["amount"] > largest["amount"]:
            largest = item
    return largest

def totals_by_month(expenses):
    monthly = {}
    for item in expenses:
        month = item["date"][:7]  # First 7 chars, e.g., '2025-03'
        monthly[month] = monthly.get(month, 0.0) + item["amount"]
    return monthly

def main():
    expenses = load_expenses("data/expenses.csv")

    while True:
        print("\n--- Expense Tracker Menu ---")
        print("1) Show all expenses")
        print("2) Totals by category")
        print("3) Biggest expense")
        print("4) Totals by month")
        print("5) Quit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            print(f"\n{'Date':<12} {'Category':<15} {'Description':<28} {'Amount':>8}")
            print("-" * 66)
            for exp in expenses:
                print(f"{exp['date']:<12} {exp['category']:<15} {exp['description']:<28} {exp['amount']:>8.2f}")
            print("-" * 66)
            print(f"{'Total Spent:':<57} {total_spent(expenses):>8.2f}")

        elif choice == "2":
            print(f"\n{'Category':<15} {'Total':>10}")
            print("-" * 26)
            cat_totals = totals_by_category(expenses)
            for cat, amt in cat_totals.items():
                print(f"{cat:<15} {amt:>10.2f}")
            print("-" * 26)
            print(f"{'Overall Total':<15} {total_spent(expenses):>10.2f}")

        elif choice == "3":
            top = biggest_expense(expenses)
            if top:
                print(f"\nBiggest Expense: {top['description']} ({top['category']}) on {top['date']} — {top['amount']:.2f}")

        elif choice == "4":
            print(f"\n{'Month':<12} {'Total':>10}")
            print("-" * 23)
            for month, amt in totals_by_month(expenses).items():
                print(f"{month:<12} {amt:>10.2f}")

        elif choice == "5":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")

if __name__ == "__main__":
    data = load_expenses("data/expenses.csv")
    print("Total spent:", total_spent(data))
    print("Totals by category:", totals_by_category(data))
    print("Biggest expense:", biggest_expense(data))