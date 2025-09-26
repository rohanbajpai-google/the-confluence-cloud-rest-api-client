from enum import Enum

class AsyncConvertContentBodyRequestTo(str, Enum):
    EXPORT_VIEW = "export_view"

    def __str__(self) -> str:
        return str(self.value)
