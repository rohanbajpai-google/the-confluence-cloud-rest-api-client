from enum import Enum

class GetBlueprintTemplatesExpandItem(str, Enum):
    BODY = "body"
    BODY_STORAGE = "body.storage"

    def __str__(self) -> str:
        return str(self.value)
