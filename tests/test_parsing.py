import pytest
from gradebook.parsing import parse_line, load_file
from gradebook.errors import RecordFormatError


def test_parse_valid_line():
    record = parse_line("Alice,92")
    assert record.name == "Alice"
    assert record.score == 92


@pytest.mark.parametrize(
    "raw",
    [
        "Alice",
        "Bob,abc",
        "Charlie,80,Extra"
    ]
)
def test_invalid_lines(raw):
    with pytest.raises(RecordFormatError):
        parse_line(raw)


def test_load_file(tmp_path):
    file_path = tmp_path / "trainees.txt"
    file_path.write_text(
        "Alice,92\nBob,78\nInvalidRecord\n",
        encoding="utf-8"
    )

    records = load_file(str(file_path))

    assert len(records) == 2


def test_load_empty_file(tmp_path):
    file_path = tmp_path / "empty.txt"
    file_path.write_text("", encoding="utf-8")

    records = load_file(str(file_path))

    assert records == []
