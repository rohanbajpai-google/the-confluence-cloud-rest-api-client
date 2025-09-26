from enum import Enum

class FindSourcesForTargetExpandItem(str, Enum):
    RELATIONDATA = "relationData"
    SOURCE = "source"
    TARGET = "target"

    def __str__(self) -> str:
        return str(self.value)
