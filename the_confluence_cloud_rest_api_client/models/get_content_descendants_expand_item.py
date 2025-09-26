from enum import Enum

class GetContentDescendantsExpandItem(str, Enum):
    ATTACHMENT = "attachment"
    COMMENT = "comment"
    PAGE = "page"

    def __str__(self) -> str:
        return str(self.value)
