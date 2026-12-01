import requests
from gradebook.services import fetch, add_record
from gradebook.models import TraineeRecord


class MockResponse:
    def raise_for_status(self):
        pass

    def json(self):
        return {"id": 1, "name": "Alice"}


def test_fetch_success(monkeypatch):
    def mock_get(url, timeout):
        return MockResponse()

    monkeypatch.setattr(
        "gradebook.services.requests.get",
        mock_get
    )

    assert fetch(1) == {"id": 1, "name": "Alice"}


def test_fetch_timeout(monkeypatch):
    def mock_get(url, timeout):
        raise requests.exceptions.Timeout()

    monkeypatch.setattr(
        "gradebook.services.requests.get",
        mock_get
    )

    assert fetch(1) is None


def test_fetch_connection_error(monkeypatch):
    def mock_get(url, timeout):
        raise requests.exceptions.ConnectionError()

    monkeypatch.setattr(
        "gradebook.services.requests.get",
        mock_get
    )

    assert fetch(1) is None


def test_fetch_http_error(monkeypatch):
    def mock_get(url, timeout):
        raise requests.exceptions.HTTPError()

    monkeypatch.setattr(
        "gradebook.services.requests.get",
        mock_get
    )

    assert fetch(1) is None


def test_fetch_request_error(monkeypatch):
    def mock_get(url, timeout):
        raise requests.exceptions.RequestException()

    monkeypatch.setattr(
        "gradebook.services.requests.get",
        mock_get
    )

    assert fetch(1) is None


def test_add_record():
    records = []

    result = add_record(records, "Alice", 90)

    assert len(records) == 1
    assert result.name == "Alice"
    assert result.score == 90
