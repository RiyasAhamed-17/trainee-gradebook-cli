class GradebookError(Exception):
    """Base exception for gradebook errors."""


class RecordFormatError(GradebookError):
    """Raised when a record has an invalid format."""


class ScoreRangeError(GradebookError):
    """Raised when a score is outside the valid range."""

    def __init__(self, value):
        self.value = value
        super().__init__(
            f"Score must be between 0 and 100, got {value}"
        )