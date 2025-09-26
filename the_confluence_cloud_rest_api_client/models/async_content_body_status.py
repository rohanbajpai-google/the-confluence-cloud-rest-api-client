from enum import Enum

class AsyncContentBodyStatus(str, Enum):
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"
    QUEUED = "QUEUED"
    RERUNNING = "RERUNNING"
    WORKING = "WORKING"

    def __str__(self) -> str:
        return str(self.value)
