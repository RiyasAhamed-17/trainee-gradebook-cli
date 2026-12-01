import logging
from pathlib import Path

from .models import TraineeRecord
from .errors import RecordFormatError

logger = logging.getLogger(__name__)


def parse_line(raw: str) -> TraineeRecord:
    try:
        name, score = raw.strip().split(",")
        return TraineeRecord(name.strip(), int(score.strip()))

    except (ValueError, TypeError) as error:
        raise RecordFormatError(
            f"Invalid record: {raw.strip()}"
        ) from error


def load_file(path: str) -> list[TraineeRecord]:
    records = []

    for line_number, line in enumerate(
        Path(path).read_text(encoding="utf-8").splitlines(),
        start=1
    ):
        if not line.strip():
            continue

        try:
            records.append(parse_line(line))

        except RecordFormatError as error:
            logger.warning(
                "Skipping line %s: %s",
                line_number,
                error
            )

    return records