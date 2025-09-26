from enum import Enum

class CopyPageRequestDestinationType(str, Enum):
    EXISTING_PAGE = "existing_page"
    PARENT_CONTENT = "parent_content"
    PARENT_PAGE = "parent_page"
    SPACE = "space"

    def __str__(self) -> str:
        return str(self.value)
