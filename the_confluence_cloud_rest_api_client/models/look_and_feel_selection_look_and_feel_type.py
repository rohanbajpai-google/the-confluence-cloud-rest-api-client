from enum import Enum

class LookAndFeelSelectionLookAndFeelType(str, Enum):
    CUSTOM = "custom"
    GLOBAL = "global"
    THEME = "theme"

    def __str__(self) -> str:
        return str(self.value)
