class VirtualClock:
    def __init__(self,start_ms: int=0)->None:
        if isinstance(start_ms,bool) or not isinstance(start_ms,int):
            raise TypeError("Clock time must be an integer")

        if start_ms<0:
            raise ValueError("Clock time cannot be negative")
        self._now_ms=start_ms

    @property
    def now_ms()->int:
        return self.now_ms

    def advance_to(self, timestamp_ms:int)->None:
        if isinstance(timestamp_ms,bool) or not isinstance(timestamp_ms,int):
            raise TypeError("Timestamp must be an integer")

        if timestamp_ms<self._now_ms:
            raise ValueError("Virtual clock cannot move backwards")

        self._now_ms=timestamp_ms