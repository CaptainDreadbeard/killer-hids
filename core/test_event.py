from core.event_bus import event_bus

def test_event():
    event_bus.publish(
            "test_event",
            {"message": "FEEL MY KILLER HEARTBEAT HIDS SYSTEM ALIVE"}
    )