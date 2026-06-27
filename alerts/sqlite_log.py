import sqlite3
import json
from datetime import datetime
import os

DB_PATH = "storage/events.db"

# Ensure DB exists and schema is applied
def init_db():
    os.makedirs("storage", exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    with open("storage/schema.sql", "r") as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()

init_db()

def sqlite_log_handler(event_type, data):
    conn =sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    entry = (
        datetime.utcnow().isoformat(),
        event_type,
        data.get("path") if isinstance(data, dict) else None,
        json.dumps(data),
    )

    cursor.execute(
        "INSERT INTO events (timestamp, event_type, path, data) VALUES (?, ?, ?, ?)",
        entry
    )

    conn.commit()
    conn.close()
