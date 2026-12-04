"""Test configuration from environment variables (optionally a local .env file)."""

from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    base_url: str
    user: str
    password: str
    basic_auth_user: str
    basic_auth_password: str


def load_settings() -> Settings:
    return Settings(
        base_url=os.getenv("BASE_URL", "https://the-internet.herokuapp.com"),
        user=os.getenv("APP_USER", "tomsmith"),
        password=os.getenv("APP_PASSWORD", ""),
        basic_auth_user=os.getenv("BASIC_AUTH_USER", "admin"),
        basic_auth_password=os.getenv("BASIC_AUTH_PASSWORD", ""),
    )
