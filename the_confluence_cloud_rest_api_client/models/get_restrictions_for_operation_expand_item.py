from enum import Enum

class GetRestrictionsForOperationExpandItem(str, Enum):
    CONTENT = "content"
    RESTRICTIONS_GROUP = "restrictions.group"
    RESTRICTIONS_USER = "restrictions.user"

    def __str__(self) -> str:
        return str(self.value)
