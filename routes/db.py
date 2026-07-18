import sqlite3

DATABASE = "university.db"

def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = (sqlite3.Row)
    conn.execute("PRAGMA foreign_key = ON")
    return conn