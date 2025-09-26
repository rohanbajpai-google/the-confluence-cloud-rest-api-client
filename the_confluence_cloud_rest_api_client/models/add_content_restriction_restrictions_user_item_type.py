from enum import Enum

class AddContentRestrictionRestrictionsUserItemType(str, Enum):
    ANONYMOUS = "anonymous"
    KNOWN = "known"
    UNKNOWN = "unknown"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
