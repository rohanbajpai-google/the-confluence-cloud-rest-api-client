from enum import Enum

class GetLabelsForSpacePrefix(str, Enum):
    GLOBAL = "global"
    MY = "my"
    TEAM = "team"

    def __str__(self) -> str:
        return str(self.value)
