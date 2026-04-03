import os

from cs50 import SQL
from flask import Flask, redirect, render_template, request

# Configure application
app = Flask(__name__)
app.secret_key = os.urandom(24)

# Ensure templates are auto-reloaded
app.config["TEMPLATES_AUTO_RELOAD"] = True

# Configure CS50 Library to use SQLite database
db = SQL("sqlite:///birthdays.db")


@app.after_request
def after_request(response):
    """Ensure responses aren't cached"""
    response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
    response.headers["Expires"] = 0
    response.headers["Pragma"] = "no-cache"
    return response


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        day = request.form.get("day")
        month = request.form.get("month")

        if not name or not day or not month:
            flash("All fields are required.", "danger")
            return redirect("/")

        try:
            day = int(day)
            month = int(month)
        except (ValueError, TypeError):
            flash("Day and month must be valid numbers.", "danger")
            return redirect("/")

        if not (1 <= day <= 31):
            flash("Day must be between 1 and 31.", "danger")
            return redirect("/")

        if not (1 <= month <= 12):
            flash("Month must be between 1 and 12.", "danger")
            return redirect("/")

        db.execute(
            "INSERT INTO birthdays (name, day, month) VALUES (?, ?, ?)",
            name, day, month
        )

        return redirect("/")

    birthdays = db.execute("SELECT * FROM birthdays")
    return render_template("index.html", birthdays=birthdays)


@app.route("/delete/<int:birthday_id>", methods=["POST"])
def delete(birthday_id):
    db.execute("DELETE FROM birthdays WHERE id = ?", birthday_id)
    return redirect("/")
