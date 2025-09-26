from enum import Enum

class GetAuditRecordsForTimePeriodUnits(str, Enum):
    CENTURIES = "CENTURIES"
    DAYS = "DAYS"
    DECADES = "DECADES"
    HALF_DAYS = "HALF_DAYS"
    HOURS = "HOURS"
    MICROS = "MICROS"
    MILLIS = "MILLIS"
    MINUTES = "MINUTES"
    MONTHS = "MONTHS"
    NANOS = "NANOS"
    SECONDS = "SECONDS"
    WEEKS = "WEEKS"
    YEARS = "YEARS"

    def __str__(self) -> str:
        return str(self.value)
