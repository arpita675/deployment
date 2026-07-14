import sqlite3

import os

print("Current folder:", os.getcwd())
print("Database exists:", os.path.exists("revishare.db"))

conn = sqlite3.connect("revishare.db")
cursor = conn.cursor()

cursor.execute("PRAGMA integrity_check")
print(cursor.fetchone())
conn = sqlite3.connect("revishare.db")
cursor = conn.cursor()

cursor.execute("PRAGMA table_info(users)")
print(cursor.fetchall())

conn.close()