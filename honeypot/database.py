import sqlite3
from datetime import datetime, timezone

DB_PATH = "attempts.db"

def init_db(path=DB_PATH):
    conn = sqlite3.connect(path)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS attempts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT NOT NULL,
            ip TEXT NOT NULL,
            username TEXT,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_attempt(ip, username, password, path=DB_PATH):
    conn = sqlite3.connect(path)
    conn.execute(
        "INSERT INTO attempts (timestamp, ip, username, password) VALUES (?, ?, ?, ?)",
        (datetime.now(timezone.utc).isoformat(), ip, username, password),
    )
    conn.commit()
    conn.close()