from enum import Enum

class ContentUpdateStatus(str, Enum):
    CURRENT = "current"
    DELETED = "deleted"
    DRAFT = "draft"
    HISTORICAL = "historical"
    TRASHED = "trashed"

    def __str__(self) -> str:
        return str(self.value)
