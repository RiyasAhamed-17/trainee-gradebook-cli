from .models import TraineeRecord


def list_records(
    records: list[TraineeRecord],
    passing_only: bool = False
) -> list[TraineeRecord]:

    if passing_only:
        records = [record for record in records if record.score >= 60]

    return sorted(records, key=lambda record: record.score, reverse=True)


def summarise(records: list[TraineeRecord]) -> dict:
    if not records:
        return {
            "count": 0,
            "mean": 0,
            "min": 0,
            "max": 0,
            "grades": {}
        }

    grades: dict[str, int] = {}

    for record in records:
        grades[record.grade] = grades.get(record.grade, 0) + 1

    scores = [record.score for record in records]

    return {
        "count": len(records),
        "mean": sum(scores) / len(scores),
        "min": min(scores),
        "max": max(scores),
        "grades": grades
    }