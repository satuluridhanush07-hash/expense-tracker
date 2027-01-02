from flask import Flask, render_template, request, redirect, url_for
import db

app = Flask(__name__)
db.init_db()


@app.route("/")
def index():
    category_totals = db.totals_by_category()
    total_spent = sum(total for _, total in category_totals)
    return render_template(
        "index.html",
        total_spent=total_spent,
        category_totals=category_totals,
    )


@app.route("/expenses", methods=["GET"])
def expenses():
    month = request.args.get("month", "").strip()
    all_items = db.get_all()
    if month:
        items = [item for item in all_items if item["date"].startswith(month)]
    else:
        items = all_items
    return render_template("expenses.html", expenses=items, month=month, error=None)


@app.route("/expenses", methods=["POST"])
def add_expense():
    date = request.form.get("date", "").strip()
    category = request.form.get("category", "").strip()
    description = request.form.get("description", "").strip()
    amount_str = request.form.get("amount", "").strip()

    try:
        amount = float(amount_str)
        if amount <= 0:
            raise ValueError("Amount must be greater than zero.")
    except ValueError:
        items = db.get_all()
        return render_template(
            "expenses.html",
            expenses=items,
            month="",
            error="Please enter a valid positive amount.",
        )

    db.add_expense(date, category, amount, description)
    return redirect(url_for("expenses"))


if __name__ == "__main__":
    app.run(debug=True)