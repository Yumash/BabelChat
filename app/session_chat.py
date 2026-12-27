"""Bounded in-process history and rolling counters. No persistence."""

from collections import Counter, deque
from threading import Lock
from time import monotonic


class SessionChat:
    def __init__(self):
        self.lock = Lock()
        self.rows = deque(maxlen=100)
        self.events = deque(maxlen=30000)
        self.last_ms = None
        self.last_timing = None

    def count(self, key):
        with self.lock:
            self.events.append((monotonic(), key))

    def record(self, msg, elapsed=None):
        with self.lock:
            if msg.is_update:
                for idx, row in enumerate(self.rows):
                    if row.msg_id == msg.msg_id:
                        self.rows[idx] = msg
                        break
            else:
                self.rows.append(msg)
            if msg.translation is not None:
                self.events.append((monotonic(), "translated" if msg.translation.success else "error"))
                if elapsed is not None:
                    self.last_timing = monotonic()
                    self.last_ms = round(elapsed * 1000)

    def snapshot(self):
        with self.lock:
            cutoff = monotonic() - 300
            while self.events and self.events[0][0] < cutoff:
                self.events.popleft()
            if self.last_timing is not None and self.last_timing < cutoff:
                self.last_ms = None
            return list(reversed(self.rows)), Counter(key for _, key in self.events), self.last_ms

    def clear(self):
        with self.lock:
            self.rows.clear()
