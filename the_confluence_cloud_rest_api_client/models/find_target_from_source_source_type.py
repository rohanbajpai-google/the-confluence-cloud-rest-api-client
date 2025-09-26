from enum import Enum

class FindTargetFromSourceSourceType(str, Enum):
    CONTENT = "content"
    SPACE = "space"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
