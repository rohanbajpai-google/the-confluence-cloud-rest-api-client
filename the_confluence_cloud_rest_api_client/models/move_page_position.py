from enum import Enum

class MovePagePosition(str, Enum):
    AFTER = "after"
    APPEND = "append"
    BEFORE = "before"

    def __str__(self) -> str:
        return str(self.value)
