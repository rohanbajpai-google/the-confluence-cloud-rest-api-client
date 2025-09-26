from enum import Enum

class VersionRestoreOperationKey(str, Enum):
    RESTORE = "restore"

    def __str__(self) -> str:
        return str(self.value)
