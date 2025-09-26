from enum import Enum

class ContentBlueprintDraftType(str, Enum):
    PAGE = "page"

    def __str__(self) -> str:
        return str(self.value)
