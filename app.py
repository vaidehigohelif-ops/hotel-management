from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

import sqlite3
from datetime import date


# Create the Flask application
app = Flask(__name__)
app.secret_key = "hotel_management_secret"

def init_db():
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS reservations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            guest_name TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT NOT NULL,
            check_in TEXT NOT NULL,
            check_out TEXT NOT NULL,
            room_type TEXT NOT NULL,
            guests INTEGER NOT NULL,
            special_requests TEXT
        )
    """)

    conn.commit()
    conn.close()

# Home page route
@app.route("/")
def home():
    return render_template("index.html")

# Reservation page route
@app.route("/reservation")
def reservation():
    return render_template("reservation.html")

@app.route("/submit", methods=["POST"])
def submit():

    guest_name = request.form["guest_name"]
    phone = request.form["phone"]
    email = request.form["email"]
    check_in = request.form["check_in"]
    check_out = request.form["check_out"]
    room_type = request.form["room_type"]
    guests = request.form["guests"]
    special_requests = request.form["special_requests"]

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO reservations (
            guest_name,
            phone,
            email,
            check_in,
            check_out,
            room_type,
            guests,
            special_requests
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        guest_name,
        phone,
        email,
        check_in,
        check_out,
        room_type,
        guests,
        special_requests
    ))

    conn.commit()
    conn.close()

    flash("Reservation submitted successfully!")

    return redirect(url_for("reservation"))

# Reservations list page route
@app.route("/reservations")
def reservations():

    conn = sqlite3.connect("database.db")
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM reservations
        ORDER BY id DESC
    """)

    reservations = cursor.fetchall()
    today = date.today().isoformat()

    conn.close()

    return render_template(
        "reservations.html",
        reservations=reservations,
        today=today
    )

@app.route("/delete/<int:reservation_id>", methods=["POST"])
def delete_reservation(reservation_id):
    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM reservations WHERE id = ?",
        (reservation_id,)
    )

    conn.commit()
    deleted_count = cursor.rowcount
    conn.close()

    if deleted_count:
        flash("Reservation deleted successfully.")
    else:
        flash("Reservation not found.")

    return redirect(url_for("reservations"))

# About page route
@app.route("/about")
def about():
    return render_template("about.html")

init_db()
# Run the application
if __name__ == "__main__":
    app.run(debug=True)
