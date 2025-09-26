from enum import Enum

class GetAndAsyncConvertMacroBodyByMacroIdEmbeddedContentRender(str, Enum):
    CURRENT = "current"
    VERSION_AT_SAVE = "version-at-save"

    def __str__(self) -> str:
        return str(self.value)
