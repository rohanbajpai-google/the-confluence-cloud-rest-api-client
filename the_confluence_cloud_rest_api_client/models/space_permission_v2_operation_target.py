from enum import Enum

class SpacePermissionV2OperationTarget(str, Enum):
    ATTACHMENT = "attachment"
    BLOGPOST = "blogpost"
    COMMENT = "comment"
    PAGE = "page"
    SPACE = "space"

    def __str__(self) -> str:
        return str(self.value)
