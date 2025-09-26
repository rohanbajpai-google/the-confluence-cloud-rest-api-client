from enum import Enum

class ExportAuditRecordsFormat(str, Enum):
    CSV = "csv"
    ZIP = "zip"

    def __str__(self) -> str:
        return str(self.value)
