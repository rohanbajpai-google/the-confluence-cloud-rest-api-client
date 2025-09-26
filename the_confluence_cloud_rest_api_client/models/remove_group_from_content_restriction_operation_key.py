from enum import Enum

class RemoveGroupFromContentRestrictionOperationKey(str, Enum):
    READ = "read"
    UPDATE = "update"

    def __str__(self) -> str:
        return str(self.value)
