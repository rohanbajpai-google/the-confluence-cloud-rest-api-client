from enum import Enum

class SpaceDescriptionRepresentation(str, Enum):
    PLAIN = "plain"
    VIEW = "view"

    def __str__(self) -> str:
        return str(self.value)
