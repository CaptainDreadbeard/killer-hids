from datetime import datetime
from typing import Dict, Any, List, Callable

class EventBus:
    def __init__(self):
        # each handler must accept: handler(event_type, data)
        self.subscribers: List[Callable[[str, Dict[str, Any]], None]] = []

    def subscribe(self, handler: Callable[[str, Dict[str, Any]], None]):
        """Register a function to receive events."""        
        self.subscribers.append(handler)

    def publish(self, event_type:str, data: Dict[str, Any]):
        """Send an event to all subscribers."""
        event ={
            "timestamp": datetime.utcnow().isoformat(),
            "type": event_type,
            "data": data,
        }

        # Call each handler with (event_type, data)
        for handler in self.subscribers:
            handler(event_type, data)


# Global event bus instance
event_bus = EventBus()