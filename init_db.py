import sqlite3

conn = sqlite3.connect("database.db")
c = conn.cursor()

# Create tables
c.execute("""
CREATE TABLE IF NOT EXISTS rooms (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    type TEXT
)
""")

c.execute("""
CREATE TABLE IF NOT EXISTS bookings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    room_type TEXT,
    price INTEGER
)
""")

# Insert sample rooms
rooms = [("Standard",), ("Deluxe",), ("Suite",)]
c.executemany("INSERT INTO rooms (type) VALUES (?)", rooms)

conn.commit()
conn.close()

print("Database created successfully!")