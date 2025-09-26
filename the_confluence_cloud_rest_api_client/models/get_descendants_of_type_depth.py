from enum import Enum

class GetDescendantsOfTypeDepth(str, Enum):
    ALL = "all"
    ROOT = "root"
    VALUE_2 = "<any positive integer argument in the range of 1 and 100>"

    def __str__(self) -> str:
        return str(self.value)
