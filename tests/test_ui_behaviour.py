from playwright.sync_api import Page, expect


def test_checkboxes_toggle(page: Page, base_url):
    page.goto(f"{base_url}/checkboxes")
    boxes = page.locator("#checkboxes input[type=checkbox]")
    first, second = boxes.nth(0), boxes.nth(1)
    first.check()
    second.uncheck()
    expect(first).to_be_checked()
    expect(second).not_to_be_checked()


def test_dropdown_selection(page: Page, base_url):
    page.goto(f"{base_url}/dropdown")
    page.select_option("#dropdown", label="Option 2")
    expect(page.locator("#dropdown")).to_have_value("2")


def test_dynamic_loading_waits_for_element(page: Page, base_url):
    # The element is added to the DOM after a delay. Playwright's auto-waiting handles it, no sleeps.
    page.goto(f"{base_url}/dynamic_loading/2")
    page.get_by_role("button", name="Start").click()
    expect(page.locator("#finish")).to_have_text("Hello World!", timeout=15000)


def test_javascript_alert_accepted(page: Page, base_url):
    page.goto(f"{base_url}/javascript_alerts")
    page.once("dialog", lambda dialog: dialog.accept())
    page.get_by_role("button", name="Click for JS Alert").click()
    expect(page.locator("#result")).to_have_text("You successfully clicked an alert")


def test_add_and_remove_elements(page: Page, base_url):
    page.goto(f"{base_url}/add_remove_elements/")
    for _ in range(3):
        page.get_by_role("button", name="Add Element").click()
    delete = page.get_by_role("button", name="Delete")
    expect(delete).to_have_count(3)
    delete.first.click()
    expect(delete).to_have_count(2)
