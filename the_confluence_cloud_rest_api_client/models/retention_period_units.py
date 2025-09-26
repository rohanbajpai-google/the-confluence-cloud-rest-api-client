from enum import Enum

class RetentionPeriodUnits(str, Enum):
    CENTURIES = "CENTURIES"
    DAYS = "DAYS"
    DECADES = "DECADES"
    ERAS = "ERAS"
    FOREVER = "FOREVER"
    HALF_DAYS = "HALF_DAYS"
    HOURS = "HOURS"
    MICROS = "MICROS"
    MILLENNIA = "MILLENNIA"
    MILLIS = "MILLIS"
    MINUTES = "MINUTES"
    MONTHS = "MONTHS"
    NANOS = "NANOS"
    SECONDS = "SECONDS"
    WEEKS = "WEEKS"
    YEARS = "YEARS"

    def __str__(self) -> str:
        return str(self.value)
