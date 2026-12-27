import csv
import db

class Expense:
    def __init__(self, date, category, description, amount):
        self.date = date.strip()
        self.category = category.strip().title()
        self.description = description.strip()
        self.amount = float(amount)

    def __str__(self):
        return f"{self.date} | {self.category:<14} | {self.description:<20} | ₹{self.amount:.2f}"


class ExpenseTracker:
    def __init__(self, db_path=db.DB_NAME):
        self.db_path = db_path
        db.init_db(self.db_path)

    def add(self, date, category, amount, description=""):
        clean_date = date.strip()
        clean_category = category.strip().title()
        clean_desc = description.strip()
        clean_amount = float(amount)  # Raises ValueError if invalid
        if clean_amount <= 0:
            raise ValueError("Amount must be greater than 0.")
        return db.add_expense(
            clean_date, clean_category, clean_amount, clean_desc, self.db_path
        )

    def get_all(self):
        return db.get_all(self.db_path)

    def summary(self, month=None):
        return db.totals_by_category(month=month, db_path=self.db_path)

    def import_csv(self, path):
        imported = 0
        skipped = 0
        invalid = 0

        with open(path, mode="r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            required_cols = {"date", "category", "amount"}

            if not reader.fieldnames or not required_cols.issubset(
                {c.strip().lower() for c in reader.fieldnames}
            ):
                raise KeyError(
                    "CSV is missing required columns (need: date, category, amount)."
                )

            for row in reader:
                try:
                    # Normalize keys in case CSV headers have spaces or caps
                    clean_row = {k.strip().lower(): (v or "").strip() for k, v in row.items()}
                    added = self.add(
                        date=clean_row["date"],
                        category=clean_row["category"],
                        amount=clean_row["amount"],
                        description=clean_row.get("description", ""),
                    )
                    if added:
                        imported += 1
                    else:
                        skipped += 1
                except ValueError:
                    invalid += 1

        return {"imported": imported, "skipped": skipped, "invalid": invalid}