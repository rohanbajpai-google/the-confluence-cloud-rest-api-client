from enum import Enum

class CreateOrUpdateAttachmentsStatus(str, Enum):
    CURRENT = "current"
    DRAFT = "draft"

    def __str__(self) -> str:
        return str(self.value)
