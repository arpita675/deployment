import sqlite3

conn = sqlite3.connect("revishare.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    college TEXT NOT NULL,
    branch TEXT NOT NULL,
    semester TEXT NOT NULL,
    points INTEGER DEFAULT 0
)
""")

conn.commit()
conn.close()

print("Database created successfully!")