import db


# Helper: set up a temporary test database for each test
def setup_temp_db(tmp_path):
    test_db = tmp_path / "test_expenses.db"
    db.init_db(test_db)
    return test_db


# 1. Test rejecting an invalid/bad amount (cleaning a bad row)
def test_bad_amount_rejected(tmp_path):
    test_db = setup_temp_db(tmp_path)
    try:
        db.add_expense("2025-03-01", "Food", "invalid", "Bad data", db_path=test_db)
        assert False, "Should have raised ValueError for invalid amount"
    except ValueError:
        pass
    assert len(db.get_all(db_path=test_db)) == 0


# 2. Test category totals
def test_category_totals(tmp_path):
    test_db = setup_temp_db(tmp_path)
    db.add_expense("2025-03-01", "Food", 100.0, "Lunch", db_path=test_db)
    db.add_expense("2025-03-02", "Food", 50.0, "Snacks", db_path=test_db)
    db.add_expense("2025-03-03", "Travel", 200.0, "Bus", db_path=test_db)

    totals = dict(db.totals_by_category(db_path=test_db))
    assert totals["Food"] == 150.0
    assert totals["Travel"] == 200.0


# 3. Test the month filter
def test_month_filter(tmp_path):
    test_db = setup_temp_db(tmp_path)
    db.add_expense("2025-03-10", "Food", 120.0, "March meal", db_path=test_db)
    db.add_expense("2025-04-05", "Food", 80.0, "April meal", db_path=test_db)

    march_totals = dict(db.totals_by_category(month="2025-03", db_path=test_db))
    assert march_totals["Food"] == 120.0
    assert sum(march_totals.values()) == 120.0


# 4. Test adding an expense
def test_add_expense(tmp_path):
    test_db = setup_temp_db(tmp_path)
    inserted = db.add_expense("2025-03-15", "Books", 300.0, "Python book", db_path=test_db)
    assert inserted is True

    all_expenses = db.get_all(db_path=test_db)
    assert len(all_expenses) == 1
    assert all_expenses[0]["category"] == "Books"
    assert all_expenses[0]["amount"] == 300.0