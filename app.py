from flask import Flask, render_template, request, redirect
import sqlite3
from ai_pricing import calculate_price

app = Flask(__name__)

# Connect DB
def get_db():
    return sqlite3.connect("database.db")

@app.route('/')
def index():
    conn = get_db()
    rooms = conn.execute("SELECT * FROM rooms").fetchall()
    conn.close()
    return render_template("index.html", rooms=rooms)

@app.route('/book', methods=['GET', 'POST'])
def book():
    if request.method == 'POST':
        name = request.form['name']
        room_type = request.form['room_type']

        conn = get_db()
        
        # Count occupancy
        total_rooms = conn.execute("SELECT COUNT(*) FROM rooms").fetchone()[0]
        booked_rooms = conn.execute("SELECT COUNT(*) FROM bookings").fetchone()[0]
        
        price = calculate_price(room_type, booked_rooms, total_rooms)

        conn.execute(
            "INSERT INTO bookings (name, room_type, price) VALUES (?, ?, ?)",
            (name, room_type, price)
        )
        conn.commit()
        conn.close()

        return redirect('/dashboard')

    return render_template("booking.html")

@app.route('/dashboard')
def dashboard():
    conn = get_db()
    bookings = conn.execute("SELECT * FROM bookings").fetchall()
    conn.close()
    return render_template("dashboard.html", bookings=bookings)

if __name__ == '__main__':
    app.run(debug=True)