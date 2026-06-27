import json
from datetime import datetime

LOG_FILE = "hids_events.jsonl"

def json_log_handler(event_type, data):
    entry = {
        "timestamp": datetime.utcnow().isoformat(),
        "event_type": event_type,
        "data": data,
    }

    with open(LOG_FILE, "a") as f:
        f.write(json.dumps(entry) + "\n")
