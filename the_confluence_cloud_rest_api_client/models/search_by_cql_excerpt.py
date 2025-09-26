from enum import Enum

class SearchByCQLExcerpt(str, Enum):
    HIGHLIGHT = "highlight"
    HIGHLIGHT_UNESCAPED = "highlight_unescaped"
    INDEXED = "indexed"
    INDEXED_UNESCAPED = "indexed_unescaped"
    NONE = "none"

    def __str__(self) -> str:
        return str(self.value)
