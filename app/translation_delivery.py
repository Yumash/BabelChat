"""Bounded provider delivery for a live source that must keep reading."""

from __future__ import annotations

import logging
import threading
from collections.abc import Callable
from queue import Empty, Full, Queue

logger = logging.getLogger(__name__)


class TranslationDelivery:
    """Run pending provider work in order, independently of capture."""

    def __init__(self) -> None:
        self._pending: Queue[Callable[[], None]] = Queue(maxsize=128)
        self._stopping = threading.Event()
        self._close: Callable[[], None] | None = None
        self._worker = threading.Thread(target=self._run, name="chat-translation", daemon=True)
        self._worker.start()

    def submit(self, deliver: Callable[[], None]) -> bool:
        try:
            self._pending.put_nowait(deliver)
            return True
        except Full:
            logger.warning("Translation queue full; original remains visible")
            return False

    def stop(self, close: Callable[[], None]) -> None:
        # A request already in the provider may still use the cache on return.
        # Let the worker close it once that call has unwound.
        self._close = close
        self._stopping.set()

    def _run(self) -> None:
        try:
            while not self._stopping.is_set():
                try:
                    deliver = self._pending.get(timeout=0.1)
                except Empty:
                    continue
                if self._stopping.is_set():
                    break
                try:
                    deliver()
                except Exception:
                    logger.exception("Unable to deliver a chat translation")
        finally:
            if self._close is not None:
                self._close()
