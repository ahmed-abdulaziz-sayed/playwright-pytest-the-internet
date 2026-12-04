from __future__ import annotations

import pytest
from playwright.sync_api import Browser, Page, expect


@pytest.mark.positive
def test_checkboxes_toggle(page: Page, base_url: str):
    page.goto(f"{base_url}/checkboxes")
    boxes = page.locator("#checkboxes input[type=checkbox]")
    first, second = boxes.nth(0), boxes.nth(1)
    first.check()
    second.uncheck()
    expect(first).to_be_checked()
    expect(second).not_to_be_checked()


@pytest.mark.positive
@pytest.mark.parametrize("label, value", [("Option 1", "1"), ("Option 2", "2")])
def test_dropdown_selection(page: Page, base_url: str, label: str, value: str):
    page.goto(f"{base_url}/dropdown")
    page.select_option("#dropdown", label=label)
    expect(page.locator("#dropdown")).to_have_value(value)


@pytest.mark.smoke
@pytest.mark.positive
def test_dynamic_loading_waits_for_element(page: Page, base_url: str):
    # The element is added to the DOM after a delay. Playwright's auto-waiting handles it, no sleeps.
    page.goto(f"{base_url}/dynamic_loading/2")
    page.get_by_role("button", name="Start").click()
    expect(page.locator("#finish")).to_have_text("Hello World!", timeout=15000)


@pytest.mark.positive
@pytest.mark.parametrize(
    "button, action, result",
    [
        ("Click for JS Alert", "accept", "You successfully clicked an alert"),
        ("Click for JS Confirm", "accept", "You clicked: Ok"),
        ("Click for JS Confirm", "dismiss", "You clicked: Cancel"),
    ],
)
def test_javascript_dialogs(page: Page, base_url: str, button: str, action: str, result: str):
    page.goto(f"{base_url}/javascript_alerts")
    page.once("dialog", lambda dialog: getattr(dialog, action)())
    page.get_by_role("button", name=button).click()
    expect(page.locator("#result")).to_have_text(result)


@pytest.mark.positive
def test_javascript_prompt_text(page: Page, base_url: str):
    page.goto(f"{base_url}/javascript_alerts")
    page.once("dialog", lambda dialog: dialog.accept("sample text"))
    page.get_by_role("button", name="Click for JS Prompt").click()
    expect(page.locator("#result")).to_have_text("You entered: sample text")


@pytest.mark.positive
def test_add_and_remove_elements(page: Page, base_url: str):
    page.goto(f"{base_url}/add_remove_elements/")
    for _ in range(3):
        page.get_by_role("button", name="Add Element").click()
    delete = page.get_by_role("button", name="Delete")
    expect(delete).to_have_count(3)
    delete.first.click()
    expect(delete).to_have_count(2)


@pytest.mark.positive
def test_hover_shows_caption(page: Page, base_url: str):
    page.goto(f"{base_url}/hovers")
    figure = page.locator(".figure").first
    figure.hover()
    expect(figure.locator(".figcaption")).to_be_visible()


@pytest.mark.positive
@pytest.mark.parametrize("key, shown", [("A", "A"), ("Space", "SPACE"), ("Escape", "ESCAPE")])
def test_key_presses(page: Page, base_url: str, key: str, shown: str):
    page.goto(f"{base_url}/key_presses")
    page.locator("#target").press(key)
    expect(page.locator("#result")).to_have_text(f"You entered: {shown}")


@pytest.mark.positive
def test_basic_auth(browser: Browser, base_url: str, settings):
    context = browser.new_context(
        http_credentials={"username": settings.basic_auth_user, "password": settings.basic_auth_password}
    )
    page = context.new_page()
    page.goto(f"{base_url}/basic_auth")
    expect(page.locator(".example p")).to_contain_text("Congratulations")
    context.close()


@pytest.mark.negative
def test_basic_auth_rejects_without_credentials(page: Page, base_url: str):
    response = page.request.get(f"{base_url}/basic_auth")
    assert response.status == 401
