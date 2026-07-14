import sqlite3

conn = sqlite3.connect("revishare.db")
cursor = conn.cursor()

# Users Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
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

# Resources Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS resources(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    subject TEXT NOT NULL,
    branch TEXT NOT NULL,
    semester TEXT NOT NULL,
    resource_type TEXT NOT NULL,
    description TEXT,
    filename TEXT NOT NULL,
    uploaded_by INTEGER,
    downloads INTEGER DEFAULT 0,
    FOREIGN KEY(uploaded_by) REFERENCES users(id)
)
""")

conn.commit()
conn.close()

print("Database created successfully!")