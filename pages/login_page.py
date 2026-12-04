from __future__ import annotations

from playwright.sync_api import Page


class LoginPage:
    def __init__(self, page: Page, base_url: str) -> None:
        self.page = page
        self.base_url = base_url
        self.username = page.get_by_label("Username")
        self.password = page.get_by_label("Password")
        self.submit = page.get_by_role("button", name="Login")
        self.flash = page.locator("#flash")

    def open(self) -> LoginPage:
        self.page.goto(f"{self.base_url}/login")
        return self

    def login(self, username: str, password: str) -> None:
        self.username.fill(username)
        self.password.fill(password)
        self.submit.click()

    def logout(self) -> None:
        self.page.get_by_role("link", name="Logout").click()
