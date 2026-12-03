import sqlite3


def create_tables():
    connection = sqlite3.connect("expenses.db")
    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY,
                description TEXT NOT NULL,
                amount INTEGER NOT NULL,
                category TEXT NOT NULL,
                expense_date TEXT
            )
        """)
        columns = connection.execute("PRAGMA table_info(expenses)").fetchall()
        if "expense_date" not in {column[1] for column in columns}:
            connection.execute("ALTER TABLE expenses ADD COLUMN expense_date TEXT")

        connection.commit()
    finally:
        connection.close()


def insert_expense(description, amount, category, expense_date= None):
    connection = sqlite3.connect("expenses.db")
    try:
        connection.execute(
    "INSERT INTO expenses (description, amount, category, expense_date) "
    "VALUES (?, ?, ?, ?)",
    (description, amount, category, expense_date),
    )
        connection.commit()
    finally:
        connection.close()

def read_expenses():
    connection = sqlite3.connect("expenses.db")
    try:
        cursor = connection.execute(
            "SELECT id, description, amount, category FROM expenses ORDER BY id"
        )
        return cursor.fetchall()
    finally:
        connection.close()


def read_expenses(category=None, amount=None, start_date=None, end_date=None):
    query = "SELECT id, description, amount, category, expense_date FROM expenses"
    conditions = []
    values = []

    if category is not None:
        conditions.append("category = ?")
        values.append(category)

    if amount is not None:
        conditions.append("amount = ?")
        values.append(amount)

    if start_date is not None:
        conditions.append("expense_date >= ?")
        values.append(start_date)

    if end_date is not None:
        conditions.append("expense_date <= ?")
        values.append(end_date)

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    query += " ORDER BY id"

    connection = sqlite3.connect("expenses.db")
    try:
        return connection.execute(query, values).fetchall()
    finally:
        connection.close()


def read_expense_totals():
    connection = sqlite3.connect("expenses.db")
    try:
        cursor = connection.execute("""
            SELECT category, SUM(amount) AS total
            FROM expenses
            GROUP BY category
            ORDER BY category
        """)
        return cursor.fetchall()
    finally:
        connection.close()

def read_expense(expense_id: int):
    connection = sqlite3.connect("expenses.db")
    try:
        cursor = connection.execute(
            """
            SELECT id, description, amount, category, expense_date
            FROM expenses
            WHERE id = ?
            """,
            (expense_id,),
        )
        return cursor.fetchone()
    finally:
        connection.close()

def update_expense(expense_id, description, amount, category, expense_date=None):
    connection = sqlite3.connect("expenses.db")
    try:
        cursor = connection.execute(
        "UPDATE expenses SET description = ?, amount = ?, category = ?, expense_date = ? "
        "WHERE id = ?",
        (description, amount, category, expense_date, expense_id),
        )
        connection.commit()
        return cursor.rowcount > 0
    finally:
        connection.close()


def delete_expense(expense_id):
    connection = sqlite3.connect("expenses.db")
    try:
        cursor = connection.execute(
            "DELETE FROM expenses WHERE id = ?",
            (expense_id,),
        )
        connection.commit()
        return cursor.rowcount > 0
    finally:
        connection.close()