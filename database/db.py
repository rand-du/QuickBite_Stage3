
import sqlite3
from pathlib import Path
from werkzeug.security import generate_password_hash

DB_PATH = Path(__file__).resolve().parent.parent / "quickbite.db"
SCHEMA_PATH = Path(__file__).resolve().parent / "schema.sql"


def get_db():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def init_db():
    connection = get_db()

    try:
        schema = SCHEMA_PATH.read_text(encoding="utf-8")
        connection.executescript(schema)

        # Create or update demo accounts
        users = [
            ("student", generate_password_hash("student123"), "Student"),
            ("staff", generate_password_hash("staff123"), "Staff"),
        ]

        for username, password_hash, role in users:
            connection.execute(
                """
                INSERT INTO Users (username, password, role)
                VALUES (?, ?, ?)
                ON CONFLICT(username) DO UPDATE SET
                    password = excluded.password,
                    role = excluded.role
                """,
                (username, password_hash, role)
            )

        # Update the existing sample meals to Arabic
        connection.execute(
            """
            UPDATE MenuItems
            SET item_name = ?, description = ?, price = ?, availability = ?
            WHERE item_name = ?
            """,
            ("شاورما دجاج", "ساندويش شاورما دجاج", 2.00, "Available",
             "Chicken Sandwich")
        )

        connection.execute(
            """
            UPDATE MenuItems
            SET item_name = ?, description = ?, price = ?, availability = ?
            WHERE item_name = ?
            """,
            ("بيتزا خضار", "بيتزا بالخضار والجبنة", 2.00, "Available",
             "Cheese Pizza")
        )

        connection.execute(
            """
            UPDATE MenuItems
            SET item_name = ?, description = ?, price = ?, availability = ?
            WHERE item_name = ?
            """,
            ("عصير برتقال", "عصير برتقال طازج", 0.75, "Available",
             "Fresh Juice")
        )

        # Add the remaining sample meals if they do not exist
        sample_items = [
            ("برغر لحم", "برغر لحم طازج", 2.50, "Available"),
            ("ساندويش فلافل", "ساندويش فلافل", 0.75, "Available"),
            ("زنجر دجاج", "ساندويش زنجر دجاج", 2.25, "Available"),
        ]

        for item in sample_items:
            connection.execute(
                """
                INSERT INTO MenuItems
                (item_name, description, price, availability)
                SELECT ?, ?, ?, ?
                WHERE NOT EXISTS (
                    SELECT 1 FROM MenuItems WHERE item_name = ?
                )
                """,
                (*item, item[0])
            )

        connection.commit()

    finally:
        connection.close()
