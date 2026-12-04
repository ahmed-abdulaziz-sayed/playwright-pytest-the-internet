from __future__ import annotations

import pytest

from config import Settings, load_settings


@pytest.fixture(scope="session")
def settings() -> Settings:
    return load_settings()


@pytest.fixture(scope="session")
def base_url(settings: Settings) -> str:
    return settings.base_url
