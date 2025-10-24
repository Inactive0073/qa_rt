import os
import sys
import pytest

# Make the package importable the same way tests expect
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.models.dog_api import DogApiClient


@pytest.fixture(scope="session")
def client():
    """
    Function-scoped DogApiClient fixture.
    - Function scope isolates tests (recommended).
    - For speed you can change scope='session' to reuse one client/session across all tests.
    """
    return DogApiClient()
