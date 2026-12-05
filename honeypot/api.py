import sqlite3
from fastapi import FastAPI
from honeypot.database import DB_PATH

app = FastAPI(title="Honeypot API")

@app.get("/attempts")
def list_attempts(limit: int = 50):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    rows = conn.execute(
        "SELECT id, timestamp, ip, username FROM attempts ORDER BY id DESC LIMIT ?",
        (limit,),
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]