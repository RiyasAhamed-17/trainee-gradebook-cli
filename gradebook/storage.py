import json
from pathlib import Path
from .models import TraineeRecord


def save(records: list[TraineeRecord], path: str) -> None:
    data = [record.to_dict() for record in records]

    Path(path).write_text(
        json.dumps(data, indent=4),
        encoding="utf-8"
    )


def load(path: str) -> list[TraineeRecord]:
    data = json.loads(
        Path(path).read_text(encoding="utf-8")
    )

    return [TraineeRecord.from_dict(item) for item in data]