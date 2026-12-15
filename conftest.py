
import pytest
from api.client import JsonPlaceholderClient


@pytest.fixture
def api():
    client = JsonPlaceholderClient()
    yield client
    client.close()