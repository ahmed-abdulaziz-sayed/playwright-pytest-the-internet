import os

import pytest

BASE_URL = os.getenv("BASE_URL", "https://the-internet.herokuapp.com")


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL
