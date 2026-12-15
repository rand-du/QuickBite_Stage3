from flask import Flask, render_template, request, redirect, url_for, session, flash
from functools import wraps

from database.db import init_db, get_db
from services.auth_service import authenticate
from services.menu_service import get_menu, add_item, update_item, delete_item
from services.order_service import (
    create_order, get_orders, cancel_order, update_status, get_summary
)

app = Flask(__name__)
app.secret_key = "quickbite-local-demo-secret"


def login_required(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in first.")
            return redirect(url_for("login"))
        return function(*args, **kwargs)
    return wrapper


def staff_required(function):
    @wraps(function)
    @login_required
    def wrapper(*args, **kwargs):
        if session.get("role") != "Staff":
            flash("You are not authorized to access this page.")
            return redirect(url_for("menu"))
        return function(*args, **kwargs)
    return wrapper


@app.route("/")
def home():
    if "user_id" in session:
        return redirect(url_for("menu"))
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        user = authenticate(
            request.form.get("username", ""),
            request.form.get("password", "")
        )

        if user:
            session["user_id"] = user["user_id"]
            session["username"] = user["username"]
            session["role"] = user["role"]
            flash("Login successful.")
            return redirect(url_for("menu"))

        flash("Invalid username or password.")

    return render_template("login.html")


@app.route("/logout")
def logout():
    session.clear()
    flash("You have logged out.")
    return redirect(url_for("login"))


@app.route("/menu", methods=["GET", "POST"])
@login_required
def menu():
    if request.method == "POST":
        try:
            create_order(
                session["user_id"],
                int(request.form["item_id"]),
                int(request.form["quantity"]),
                request.form["pickup_time"]
            )
            flash("Order placed successfully.")
        except (ValueError, KeyError):
            flash("Could not place the order. Check the selected meal and quantity.")

        return redirect(url_for("menu"))

    search = request.args.get("search", "")
    items = get_menu(search)
    return render_template("menu.html", items=items, search=search)


@app.route("/orders")
@login_required
def orders():
    if session["role"] == "Staff":
        records = get_orders()
    else:
        records = get_orders(session["user_id"])

    return render_template("orders.html", orders=records)


@app.route("/cancel/<int:order_id>", methods=["POST"])
@login_required
def cancel(order_id):
    try:
        cancel_order(order_id, session["user_id"])
        flash("Order cancelled.")
    except ValueError as error:
        flash(str(error))

    return redirect(url_for("orders"))


@app.route("/staff/menu", methods=["GET", "POST"])
@staff_required
def manage_menu():
    if request.method == "POST":
        try:
            add_item(
                request.form["item_name"],
                request.form.get("description", ""),
                float(request.form["price"]),
                request.form["availability"]
            )
            flash("Menu item added.")
        except (ValueError, KeyError):
            flash("Invalid menu item details.")

        return redirect(url_for("manage_menu"))

    return render_template("manage_menu.html", items=get_menu())


@app.route("/staff/update/<int:item_id>", methods=["POST"])
@staff_required
def edit_item(item_id):
    try:
        update_item(
            item_id,
            request.form["item_name"],
            request.form.get("description", ""),
            float(request.form["price"]),
            request.form["availability"]
        )
        flash("Menu item updated.")
    except (ValueError, KeyError):
        flash("Could not update menu item.")

    return redirect(url_for("manage_menu"))


@app.route("/staff/delete/<int:item_id>", methods=["POST"])
@staff_required
def remove_item(item_id):
    try:
        delete_item(item_id)
        flash("Menu item deleted.")
    except ValueError as error:
        flash(str(error))

    return redirect(url_for("manage_menu"))


@app.route("/staff/status/<int:order_id>", methods=["POST"])
@staff_required
def change_status(order_id):
    try:
        update_status(order_id, request.form["order_status"])
        flash("Order status updated.")
    except ValueError as error:
        flash(str(error))

    return redirect(url_for("orders"))


@app.route("/staff/summary")
@staff_required
def summary():
    return render_template("summary.html", summary=get_summary())


if __name__ == "__main__":
    init_db()
    app.run(debug=True)