from enum import Enum

class AttachmentUpdateType(str, Enum):
    ATTACHMENT = "attachment"

    def __str__(self) -> str:
        return str(self.value)
