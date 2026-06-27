import argparse
import sqlite3
import json
from datetime import datetime

DB_PATH = "storage/events.db"

def parse_args():
    parser = argparse.ArgumentParser(description="Query KILLER HIDS event database")
    
    parser.add_argument("--type", help="Filter by Event Type")
    parser.add_argument("--path", help="Filter by file path substring")
    parser.add_argument("--since", help="Filter by timestamp (ISO Format)")
    parser.add_argument("--limit", type=int, help="Limit number of results", default=50)

    return parser.parse_args()

def build_query(args):
    query = "SELECT timestamp, event_type, path, data FROM events"
    conditions = []
    params = []

    if args.type:
        conditions.append("event_type = ?")
        params.append(args.type)

    if args.path:
        conditions.append("path LIKE ?")
        params.append(f"%{args.path}%")

    if args.since:
        conditions.append("timestamp > ?")
        params.append(args.since)

    if conditions:
        query += " WHERE " + " AND ".join(conditions)

    query += " ORDER BY timestamp DESC LIMIT ?"
    params.append(args.limit)

    return query, params

def main():
    args = parse_args()
    query, params = build_query(args)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    rows = cursor.execute(query, params).fetchall()
    conn.close()

    for ts, etype, path, data in rows:
        print("\n==============================")
        print(f"Timestamp: {ts}")
        print(f"Event Type: {etype}")
        print(f"Path: {path}")
        print("Data:")
        print(json.dumps(json.loads(data), indent=4))

if __name__ == "__main__":
    main()