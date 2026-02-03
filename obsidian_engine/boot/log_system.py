from dataclasses import dataclass
from enum import Enum
from typing import Callable, List


class LogLevel(str, Enum):
    INFO = "INFO"
    WARN = "WARN"
    ERROR = "ERROR"


@dataclass
class LogEntry:
    level: LogLevel
    message: str


class LogSystem:
    def __init__(self) -> None:
        self._listeners: List[Callable[[LogEntry], None]] = []

    def subscribe(self, callback: Callable[[LogEntry], None]) -> None:
        self._listeners.append(callback)

    def emit(self, level: LogLevel, message: str) -> None:
        entry = LogEntry(level=level, message=message)
        for listener in self._listeners:
            listener(entry)
