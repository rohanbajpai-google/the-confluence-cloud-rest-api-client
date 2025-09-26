from enum import Enum

class GetRelationshipExpandItem(str, Enum):
    RELATIONDATA = "relationData"
    SOURCE = "source"
    TARGET = "target"

    def __str__(self) -> str:
        return str(self.value)
