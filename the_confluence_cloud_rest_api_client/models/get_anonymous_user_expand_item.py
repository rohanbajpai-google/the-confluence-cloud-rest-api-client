from enum import Enum

class GetAnonymousUserExpandItem(str, Enum):
    OPERATIONS = "operations"

    def __str__(self) -> str:
        return str(self.value)
