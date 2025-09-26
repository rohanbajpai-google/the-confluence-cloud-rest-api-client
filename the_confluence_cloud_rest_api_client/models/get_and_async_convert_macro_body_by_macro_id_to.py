from enum import Enum

class GetAndAsyncConvertMacroBodyByMacroIdTo(str, Enum):
    EXPORT_VIEW = "export_view"
    STYLED_VIEW = "styled_view"
    VIEW = "view"

    def __str__(self) -> str:
        return str(self.value)
