from enum import Enum

class GetContentTemplateExpandItem(str, Enum):
    BODY = "body"
    BODY_STORAGE = "body.storage"

    def __str__(self) -> str:
        return str(self.value)
