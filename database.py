import sqlite3
# connect databases
conn = sqlite3.connect("expenses.db")

# cursor object
cursor = conn.cursor()

cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT
        )
    """)

cursor.execute("""
               CREATE TABLE IF NOT EXISTS expenses(
               id INTEGER PRIMARY KEY AUTOINCREMENT,
               amount REAL,
               category TEXT,
               description TEXT,
               date TEXT
               )
               """)
def close_connection():
    conn.close()
    conn.close()
conn.commit()