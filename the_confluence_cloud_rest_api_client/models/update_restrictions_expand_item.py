from enum import Enum

class UpdateRestrictionsExpandItem(str, Enum):
    CONTENT = "content"
    READ_RESTRICTIONS_GROUP = "read.restrictions.group"
    READ_RESTRICTIONS_USER = "read.restrictions.user"
    RESTRICTIONS_GROUP = "restrictions.group"
    RESTRICTIONS_USER = "restrictions.user"
    UPDATE_RESTRICTIONS_GROUP = "update.restrictions.group"
    UPDATE_RESTRICTIONS_USER = "update.restrictions.user"

    def __str__(self) -> str:
        return str(self.value)
