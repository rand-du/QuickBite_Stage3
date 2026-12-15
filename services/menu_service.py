from database.db import get_db


def get_menu(search=""):
    connection = get_db()
    items = connection.execute(
        """SELECT * FROM MenuItems
           WHERE item_name LIKE ? OR description LIKE ?
           ORDER BY item_id DESC""",
        (f"%{search}%", f"%{search}%")
    ).fetchall()
    connection.close()
    return items


def add_item(name, description, price, availability):
    if not name.strip() or price < 0:
        raise ValueError("Enter a valid name and price.")

    connection = get_db()
    connection.execute(
        """INSERT INTO MenuItems
           (item_name, description, price, availability)
           VALUES (?, ?, ?, ?)""",
        (name, description, price, availability)
    )
    connection.commit()
    connection.close()


def update_item(item_id, name, description, price, availability):
    if not name.strip() or price < 0:
        raise ValueError("Enter a valid name and price.")

    connection = get_db()
    connection.execute(
        """UPDATE MenuItems
           SET item_name=?, description=?, price=?, availability=?
           WHERE item_id=?""",
        (name, description, price, availability, item_id)
    )
    connection.commit()
    connection.close()


def delete_item(item_id):
    connection = get_db()
    used = connection.execute(
        "SELECT 1 FROM OrderItems WHERE item_id=?",
        (item_id,)
    ).fetchone()

    if used:
        connection.close()
        raise ValueError("This meal is linked to an existing order.")

    connection.execute(
        "DELETE FROM MenuItems WHERE item_id=?",
        (item_id,)
    )
    connection.commit()
    connection.close()