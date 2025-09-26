from enum import Enum

class LookAndFeelSettingsSelected(str, Enum):
    CUSTOM = "custom"
    GLOBAL = "global"

    def __str__(self) -> str:
        return str(self.value)
