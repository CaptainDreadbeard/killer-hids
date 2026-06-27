from core.config import load_config
from core.scheduler import scheduler
from core.event_bus import event_bus
from rich import print

def start_hids():
    cfg = load_config()
    print("[bold cyan]STARTING KILLER HIDS... [/bold cyan]")

    from core.test_event import test_event
    try:
        from fim.watcher import run_fim_check
        print("[Debug] FIM WATCHER imported successfully")
    except Exception as e:
        print("[Debug] FIM WATCHER FAILED to import", e)
        raise

    # Schedule jobs
    scheduler.every(5, test_event) # Killer heartbeat
    scheduler.every(5, run_fim_check) # Run FIM every 30 seconds


    # Subscribe alert handlers
    from alerts.console import console_alert_handler
    event_bus.subscribe(console_alert_handler)

    # subscribe json handler before starting scheduler
    from alerts.json_log import json_log_handler
    event_bus.subscribe(json_log_handler)

    # SQL
    from alerts.sqlite_log import sqlite_log_handler
    event_bus.subscribe(sqlite_log_handler)
    

    scheduler.start()


    print("[green]KILLER HIDS is running Press Ctrl+C to stop. [/green]")
    import time
    while True:
        time.sleep(1)

if __name__ == "__main__":
    start_hids()