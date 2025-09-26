from enum import Enum

class FindSourcesForTargetTargetType(str, Enum):
    CONTENT = "content"
    SPACE = "space"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
