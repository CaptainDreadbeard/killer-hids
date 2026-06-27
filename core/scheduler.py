import time
import threading
from typing import Callable, List

class Scheduler:
    def __init__(self):
        self.jobs: List[threading.Thread] = []

    def every(self, interval: int, func: Callable):
        "Run a function every N seconds in its own thread."
        def loop():
            while True:
                func()
                time.sleep(interval)

        t = threading.Thread(target=loop, daemon=True)
        self.jobs.append(t)

    def start(self):
        for job in self.jobs:
            job.start()
scheduler = Scheduler()
