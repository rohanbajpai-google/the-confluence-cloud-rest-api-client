from enum import Enum

class SearchByCQLSitePermissionTypeFilter(str, Enum):
    ALL = "all"
    EXTERNALCOLLABORATOR = "externalCollaborator"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)
