from enum import Enum

class GetUserExpandItem(str, Enum):
    ISEXTERNALCOLLABORATOR = "isExternalCollaborator"
    OPERATIONS = "operations"
    PERSONALSPACE = "personalSpace"

    def __str__(self) -> str:
        return str(self.value)
