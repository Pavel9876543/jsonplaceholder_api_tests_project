"""Shared pytest fixtures for API tests."""

import pytest
import requests


@pytest.fixture(scope="session")
def base_url() -> str:
    """Return the base URL for JSONPlaceholder API."""
    return "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="session")
def http_session() -> requests.Session:
    """
    Create a reusable HTTP session for all tests.

    The session is closed after the test session finishes, so it is not
    recreated for every single test case.
    """
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})

    yield session

    session.close()


@pytest.fixture(scope="session")
def request_timeout() -> int:
    """Return default request timeout in seconds."""
    return 10
