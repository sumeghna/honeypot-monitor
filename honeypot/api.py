import sqlite3

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from honeypot.database import DB_PATH

app = FastAPI(title="Honeypot API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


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


@app.get("/stats")
def get_stats():
    conn = sqlite3.connect(DB_PATH)
    per_hour = conn.execute(
        "SELECT substr(timestamp, 1, 13) AS hour, COUNT(*) AS count "
        "FROM attempts GROUP BY hour ORDER BY hour"
    ).fetchall()
    top_users = conn.execute(
        "SELECT username, COUNT(*) AS count FROM attempts "
        "WHERE username IS NOT NULL AND username != '' "
        "GROUP BY username ORDER BY count DESC LIMIT 5"
    ).fetchall()
    conn.close()
    return {
        "per_hour": [{"hour": h, "count": c} for h, c in per_hour],
        "top_usernames": [{"username": u, "count": c} for u, c in top_users],
    }