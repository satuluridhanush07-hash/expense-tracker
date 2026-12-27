import sqlite3

DB_NAME = "expenses.db"


def get_connection(db_path=DB_NAME):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row  # Lets us access columns by name
    return conn


def init_db(db_path=DB_NAME):
    with get_connection(db_path) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                date TEXT NOT NULL,
                category TEXT NOT NULL,
                amount REAL NOT NULL,
                description TEXT NOT NULL,
                UNIQUE(date, category, amount, description)
            )
        """)
        conn.commit()


def add_expense(date, category, amount, description, db_path=DB_NAME):
    """Returns True if inserted, False if it was a duplicate."""
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT OR IGNORE INTO expenses (date, category, amount, description)
            VALUES (?, ?, ?, ?)
            """,
            (date, category, float(amount), description),
        )
        conn.commit()
        return cursor.rowcount > 0


def get_all(db_path=DB_NAME):
    with get_connection(db_path) as conn:
        rows = conn.execute(
            "SELECT id, date, category, amount, description FROM expenses ORDER BY date DESC, id DESC"
        ).fetchall()
        return [dict(row) for row in rows]


def totals_by_category(month=None, db_path=DB_NAME):
    with get_connection(db_path) as conn:
        if month:
            rows = conn.execute(
                """
                SELECT category, SUM(amount) AS total
                FROM expenses
                WHERE date LIKE ?
                GROUP BY category
                ORDER BY total DESC
                """,
                (f"{month}%",),
            ).fetchall()
        else:
            rows = conn.execute(
                """
                SELECT category, SUM(amount) AS total
                FROM expenses
                GROUP BY category
                ORDER BY total DESC
                """
            ).fetchall()
        return [(row["category"], row["total"]) for row in rows]