from enum import Enum

class GetContentStateStatus(str, Enum):
    ARCHIVED = "archived"
    CURRENT = "current"
    DRAFT = "draft"

    def __str__(self) -> str:
        return str(self.value)
