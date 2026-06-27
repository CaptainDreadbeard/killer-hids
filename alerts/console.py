from rich import print

def console_alert_handler(event):
    print(f"[bold red]ALERT[/bold red] {event['timestamp']} - {event['type']}")
    print(event["data"])

def console_alert_handler(event_type, data):
    if event_type == "file_permission_changed":
        print(f"[yellow]PERMISSION CHANGED[/yellow] {data}")

    elif event_type == "file_owner_changed":
        print(f"[yellow]OWNER/GROUP CHANGED[/yellow] {data}")

    elif event_type == "file_size_changed":
        print(f"[yellow]SIZE CHANGED[/yellow] {data}")

    elif event_type == "file_timestamp_changed":
        print(f"[yellow]TIMESTAMP CHANGED[/yellow] {data}")

    
    # existing handlers