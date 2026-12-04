from __future__ import annotations

import json
from pathlib import Path

import pytest
from playwright.sync_api import Page, expect

from config import Settings
from pages.login_page import LoginPage

CASES = json.loads((Path(__file__).parent / "data" / "login_cases.json").read_text())


@pytest.mark.smoke
@pytest.mark.positive
def test_valid_login(page: Page, base_url: str, settings: Settings):
    login = LoginPage(page, base_url).open()
    login.login(settings.user, settings.password)
    expect(login.flash).to_contain_text("You logged into a secure area!")
    expect(page).to_have_url(f"{base_url}/secure")


@pytest.mark.negative
@pytest.mark.parametrize("case", CASES, ids=[c["id"] for c in CASES])
def test_invalid_login(page: Page, base_url: str, case: dict):
    login = LoginPage(page, base_url).open()
    login.login(case["username"], case["password"])
    expect(login.flash).to_contain_text(case["message"])
    expect(page).to_have_url(f"{base_url}/login")


@pytest.mark.positive
def test_logout(page: Page, base_url: str, settings: Settings):
    login = LoginPage(page, base_url).open()
    login.login(settings.user, settings.password)
    login.logout()
    expect(login.flash).to_contain_text("You logged out of the secure area!")


@pytest.mark.negative
def test_secure_area_requires_login(page: Page, base_url: str):
    page.goto(f"{base_url}/secure")
    expect(page).to_have_url(f"{base_url}/login")
    expect(page.locator("#flash")).to_contain_text("You must login to view the secure area!")
