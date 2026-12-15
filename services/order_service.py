from datetime import datetime
from database.db import get_db


def create_order(user_id, item_id, quantity, pickup_time):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero.")

    connection = get_db()

    item = connection.execute(
        """SELECT * FROM MenuItems
           WHERE item_id=? AND availability='Available'""",
        (item_id,)
    ).fetchone()

    if not item:
        connection.close()
        raise ValueError("This meal is not available.")

    cursor = connection.execute(
        """INSERT INTO Orders
           (user_id, order_date, pickup_time, order_status)
           VALUES (?, ?, ?, 'Pending')""",
        (user_id, datetime.now().isoformat(timespec="seconds"), pickup_time)
    )

    order_id = cursor.lastrowid

    connection.execute(
        """INSERT INTO OrderItems (order_id, item_id, quantity)
           VALUES (?, ?, ?)""",
        (order_id, item_id, quantity)
    )

    connection.commit()
    connection.close()
    return order_id


def get_orders(user_id=None):
    connection = get_db()
    query = """
        SELECT Orders.*, Users.username,
               GROUP_CONCAT(MenuItems.item_name || ' x' || OrderItems.quantity) AS meals
        FROM Orders
        JOIN Users ON Users.user_id = Orders.user_id
        JOIN OrderItems ON OrderItems.order_id = Orders.order_id
        JOIN MenuItems ON MenuItems.item_id = OrderItems.item_id
    """
    params = ()

    if user_id is not None:
        query += " WHERE Orders.user_id = ?"
        params = (user_id,)

    query += " GROUP BY Orders.order_id ORDER BY Orders.order_id DESC"

    orders = connection.execute(query, params).fetchall()
    connection.close()
    return orders


def cancel_order(order_id, user_id):
    connection = get_db()
    order = connection.execute(
        """SELECT * FROM Orders
           WHERE order_id=? AND user_id=?""",
        (order_id, user_id)
    ).fetchone()

    if not order or order["order_status"] != "Pending":
        connection.close()
        raise ValueError("Only your Pending orders can be cancelled.")

    connection.execute(
        "UPDATE Orders SET order_status='Cancelled' WHERE order_id=?",
        (order_id,)
    )
    connection.commit()
    connection.close()


def update_status(order_id, status):
    allowed = ["Preparing", "Ready", "Completed"]

    if status not in allowed:
        raise ValueError("Invalid order status.")

    connection = get_db()
    connection.execute(
        "UPDATE Orders SET order_status=? WHERE order_id=?",
        (status, order_id)
    )
    connection.commit()
    connection.close()


def get_summary():
    connection = get_db()
    result = connection.execute(
        """SELECT order_status, COUNT(*) AS total
           FROM Orders GROUP BY order_status"""
    ).fetchall()
    connection.close()
    return result