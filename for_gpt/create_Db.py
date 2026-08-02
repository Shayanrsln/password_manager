# password manager with sql database
# meaning = steampass == "password test"
# users password like -> users : "passwords"list:"
# ~users/ ~passwords
import sqlite3

def con():
    conn = sqlite3.connect("database.DB")
    conn.execute("PRAGMA foreign_keys = ON")
    return conn

def sql_tbl(conn):
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            password TEXT
        )
    """)

    cursor.execute("""CREATE TABLE IF NOT EXISTS passwords(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usrid INTEGER,
    app_name TEXT,
    pass TEXT,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (usrid)
        REFERENCES users(id)
        ON DELETE CASCADE)""")

    conn.commit()

conn = con()
sql_tbl(conn)
conn.close()