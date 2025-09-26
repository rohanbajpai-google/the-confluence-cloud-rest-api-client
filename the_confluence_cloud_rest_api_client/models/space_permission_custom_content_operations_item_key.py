from enum import Enum

class SpacePermissionCustomContentOperationsItemKey(str, Enum):
    CREATE = "create"
    DELETE = "delete"
    READ = "read"

    def __str__(self) -> str:
        return str(self.value)
