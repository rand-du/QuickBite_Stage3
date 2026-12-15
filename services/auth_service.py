from werkzeug.security import check_password_hash
from database.db import get_db


def authenticate(username, password):
    connection = get_db()
    user = connection.execute(
        "SELECT * FROM Users WHERE username = ?",
        (username,)
    ).fetchone()
    connection.close()

    if user and check_password_hash(user["password"], password):
        return dict(user)

    return None