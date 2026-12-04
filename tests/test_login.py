import pytest
from playwright.sync_api import Page, expect

from pages.login_page import LoginPage


def test_valid_login(page: Page, base_url):
    login = LoginPage(page, base_url).open()
    login.login("tomsmith", "SuperSecretPassword!")  # public demo credentials from the page itself
    expect(login.flash).to_contain_text("You logged into a secure area!")
    expect(page).to_have_url(f"{base_url}/secure")


@pytest.mark.parametrize(
    "username, password, message",
    [
        ("tomsmith", "wrong", "Your password is invalid!"),
        ("nobody", "SuperSecretPassword!", "Your username is invalid!"),
    ],
)
def test_invalid_login(page: Page, base_url, username, password, message):
    login = LoginPage(page, base_url).open()
    login.login(username, password)
    expect(login.flash).to_contain_text(message)


def test_logout(page: Page, base_url):
    login = LoginPage(page, base_url).open()
    login.login("tomsmith", "SuperSecretPassword!")
    page.get_by_role("link", name="Logout").click()
    expect(login.flash).to_contain_text("You logged out of the secure area!")
