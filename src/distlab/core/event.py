from dataclasses import dataclass
from collections.abc import Callable

@dataclass(frozen=True, slots=True)
class Event:
    time_ms: int
    name: str
    action: Callable[[], None]


    def __post__init__(self)->None:
        if isinstance(self.time_ms,bool) or not isinstance(self.time_ms,int):
            raise TypeError("Event must be an integer")

        if self.time_ms<0:
            raise ValueError("Event time cannot be negative")

        if not self.name or not self.name.strip():
            raise ValueError("Event name cannot be empty")

        if not callable(self.action):
            raise TypeError("Event action must be callable")
        