class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date.strip()
        self.category = category.strip().title()
        self.description = description.strip()
        self.amount = float(amount)

    def __str__(self):
        return f"{self.date} | {self.category:<14} | {self.description:<20} | ₹{self.amount:.2f}"


class ExpenseTracker:
    def __init__(self):
        self.expenses = []

    def add_expense(self, expense):
        self.expenses.append(expense)

    def view_all(self):
        if not self.expenses:
            print("No expenses recorded.")
            return
        print("\nDate       | Category       | Description          | Amount")
        print("-" * 65)
        for exp in self.expenses:
            print(exp)

    def total_by_category(self):
        totals = {}
        for exp in self.expenses:
            totals[exp.category] = totals.get(exp.category, 0.0) + exp.amount
        return {k: round(v, 2) for k, v in totals.items()}

    def search_by_description(self, keyword):
        keyword = keyword.strip().lower()
        return [exp for exp in self.expenses if keyword in exp.description.lower()]
