from enum import Enum

class GetGroupsAccessType(str, Enum):
    ADMIN = "admin"
    SITE_ADMIN = "site-admin"
    USER = "user"

    def __str__(self) -> str:
        return str(self.value)
