from gradebook.models import TraineeRecord
from gradebook.reports import list_records, summarise


def test_list_records():
    records = [
        TraineeRecord("Alice", 70),
        TraineeRecord("Bob", 90),
        TraineeRecord("Charlie", 50)
    ]

    result = list_records(records)

    assert [record.name for record in result] == [
        "Bob", "Alice", "Charlie"
    ]


def test_list_passing_records():
    records = [
        TraineeRecord("Alice", 70),
        TraineeRecord("Bob", 90),
        TraineeRecord("Charlie", 50)
    ]

    result = list_records(records, passing_only=True)

    assert [record.name for record in result] == [
        "Bob", "Alice"
    ]


def test_summarise_records():
    records = [
        TraineeRecord("Alice", 90),
        TraineeRecord("Bob", 75),
        TraineeRecord("Charlie", 55)
    ]

    result = summarise(records)

    assert result["count"] == 3
    assert result["mean"] == pytest.approx(220 / 3)
    assert result["min"] == 55
    assert result["max"] == 90
    assert result["grades"] == {"A": 1, "B": 1, "C": 1}


def test_summarise_empty_records():
    result = summarise([])

    assert result == {
        "count": 0,
        "mean": 0,
        "min": 0,
        "max": 0,
        "grades": {}
    }


import pytest
