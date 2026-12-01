from gradebook.models import TraineeRecord
from gradebook.storage import save, load


def test_json_round_trip(tmp_path):
    records = [
        TraineeRecord("Alice", 92),
        TraineeRecord("Bob", 78)
    ]

    file_path = tmp_path / "records.json"

    save(records, str(file_path))
    loaded_records = load(str(file_path))

    assert loaded_records == records