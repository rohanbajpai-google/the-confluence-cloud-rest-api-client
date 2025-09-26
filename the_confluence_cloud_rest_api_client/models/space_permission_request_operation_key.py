from enum import Enum

class SpacePermissionRequestOperationKey(str, Enum):
    ADMINISTER = "administer"
    ARCHIVE = "archive"
    COPY = "copy"
    CREATE = "create"
    DELETE = "delete"
    EXPORT = "export"
    MOVE = "move"
    PURGE = "purge"
    PURGE_VERSION = "purge_version"
    READ = "read"
    RESTORE = "restore"
    RESTRICT_CONTENT = "restrict_content"
    UPDATE = "update"
    USE = "use"

    def __str__(self) -> str:
        return str(self.value)
