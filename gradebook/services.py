import logging
import requests
from .models import TraineeRecord

logger = logging.getLogger(__name__)


def fetch(trainee_id: int) -> dict | None:
    url = f"https://jsonplaceholder.typicode.com/users/{trainee_id}"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        logger.error("API request timed out")

    except requests.exceptions.ConnectionError:
        logger.error("Unable to connect to API")

    except requests.exceptions.HTTPError:
        logger.error("HTTP error occurred")

    except requests.exceptions.RequestException:
        logger.error("API request failed")

    return None


def add_record(records: list[TraineeRecord], name: str, score: int):
    record = TraineeRecord(name, score)
    records.append(record)
    return record