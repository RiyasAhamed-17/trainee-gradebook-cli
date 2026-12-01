import pytest
from gradebook.models import TraineeRecord
from gradebook.errors import ScoreRangeError


@pytest.mark.parametrize(
    "score, expected_grade",
    [
        (0, "F"),
        (49, "F"),
        (50, "C"),
        (69, "C"),
        (70, "B"),
        (84, "B"),
        (85, "A"),
        (100, "A"),
    ]
)
def test_grade_calculation(score, expected_grade):
    record = TraineeRecord("Alice", score)
    assert record.grade == expected_grade


@pytest.mark.parametrize("score", [-1, 101])
def test_invalid_score(score):
    with pytest.raises(ScoreRangeError):
        TraineeRecord("Alice", score)