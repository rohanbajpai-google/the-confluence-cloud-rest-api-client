from enum import Enum

class SearchUserSitePermissionTypeFilter(str, Enum):
    ALL = "all"
    EXTERNALCOLLABORATOR = "externalCollaborator"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)
