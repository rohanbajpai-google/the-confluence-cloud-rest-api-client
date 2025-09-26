from enum import Enum

class GetRestrictionsForOperationOperationKey(str, Enum):
    READ = "read"
    UPDATE = "update"

    def __str__(self) -> str:
        return str(self.value)
