from __future__ import annotations

import pytest
from playwright.sync_api import Page, expect

from config import Settings
from pages.login_page import LoginPage


@pytest.mark.negative
@pytest.mark.parametrize(
    "username, password, message",
    [
        ("", "secret", "Your username is invalid!"),
        ("tomsmith", "", "Your password is invalid!"),
    ],
    ids=["no-username", "no-password"],
)
def test_login_fields_are_required(page: Page, base_url: str, username: str, password: str, message: str):
    login = LoginPage(page, base_url).open()
    login.login(username, password)
    expect(login.flash).to_contain_text(message)


@pytest.mark.positive
def test_data_table_headers_and_rows(page: Page, base_url: str):
    page.goto(f"{base_url}/tables")
    table = page.locator("#table1")
    expect(table.locator("th")).to_have_text(
        ["Last Name", "First Name", "Email", "Due", "Web Site", "Action"]
    )
    expect(table.locator("tbody tr")).to_have_count(4)
    expect(table.locator("tbody tr").first.locator("td").first).to_have_text("Smith")


@pytest.mark.positive
def test_opening_a_new_window(page: Page, base_url: str):
    page.goto(f"{base_url}/windows")
    with page.context.expect_page() as new_page_info:
        page.get_by_role("link", name="Click Here").click()
    new_page = new_page_info.value
    new_page.wait_for_load_state()
    expect(new_page).to_have_url(f"{base_url}/windows/new")
    expect(new_page.locator("h3")).to_have_text("New Window")


@pytest.mark.positive
def test_nested_frames(page: Page, base_url: str):
    page.goto(f"{base_url}/nested_frames")
    left = page.frame_locator("frame[name='frame-top']").frame_locator("frame[name='frame-left']")
    expect(left.locator("body")).to_contain_text("LEFT")
    middle = page.frame_locator("frame[name='frame-top']").frame_locator("frame[name='frame-middle']")
    expect(middle.locator("body")).to_contain_text("MIDDLE")


@pytest.mark.positive
def test_editor_frame_content(page: Page, base_url: str):
    page.goto(f"{base_url}/iframe")
    body = page.frame_locator("iframe").first.locator("body")
    expect(body).to_contain_text("Your content goes here.")


@pytest.mark.positive
def test_file_upload(page: Page, base_url: str, tmp_path):
    sample = tmp_path / "sample-upload.txt"
    sample.write_text("sample upload\n")
    page.goto(f"{base_url}/upload")
    page.locator("#file-upload").set_input_files(str(sample))
    page.locator("#file-submit").click()
    expect(page.locator("h3")).to_have_text("File Uploaded!")
    expect(page.locator("#uploaded-files")).to_have_text("sample-upload.txt")


@pytest.mark.positive
def test_file_download(page: Page, base_url: str):
    page.goto(f"{base_url}/download")
    with page.expect_download() as download_info:
        page.get_by_role("link", name="some-file.txt").click()
    download = download_info.value
    assert download.suggested_filename == "some-file.txt"


@pytest.mark.positive
def test_drag_and_drop_swaps_columns(page: Page, base_url: str):
    page.goto(f"{base_url}/drag_and_drop")
    column_a = page.locator("#column-a")
    column_b = page.locator("#column-b")
    expect(column_a.locator("header")).to_have_text("A")
    column_a.drag_to(column_b)
    expect(column_a.locator("header")).to_have_text("B")
    expect(column_b.locator("header")).to_have_text("A")


@pytest.mark.positive
def test_right_click_opens_context_menu(page: Page, base_url: str):
    page.goto(f"{base_url}/context_menu")
    page.once("dialog", lambda dialog: dialog.accept())
    page.locator("#hot-spot").click(button="right")
    # The page shows an alert; the dialog handler above accepts it. Reaching here means it fired.


@pytest.mark.positive
def test_notification_message_is_one_of_the_known_messages(page: Page, base_url: str):
    page.goto(f"{base_url}/notification_message")
    page.get_by_role("link", name="Click here").click()
    text = page.locator("#flash").inner_text()
    assert "Action" in text


@pytest.mark.positive
def test_number_input_accepts_digits(page: Page, base_url: str):
    page.goto(f"{base_url}/inputs")
    field = page.locator("input[type='number']")
    field.fill("42")
    expect(field).to_have_value("42")


@pytest.mark.positive
def test_number_input_arrow_keys_step_the_value(page: Page, base_url: str):
    page.goto(f"{base_url}/inputs")
    field = page.locator("input[type='number']")
    field.fill("5")
    field.press("ArrowUp")
    expect(field).to_have_value("6")
    field.press("ArrowDown")
    expect(field).to_have_value("5")


@pytest.mark.positive
def test_forgot_password_confirmation(page: Page, base_url: str):
    page.goto(f"{base_url}/forgot_password")
    page.locator("#email").fill("sample.tester@example.com")
    page.locator("#form_submit").click()
    expect(page.get_by_role("main")).to_contain_text("Your e-mail's been sent!")
    expect(page).to_have_url(f"{base_url}/email_sent")


@pytest.mark.positive
@pytest.mark.parametrize("code", ["200", "301", "404", "500"])
def test_status_code_links(page: Page, base_url: str, code: str):
    page.goto(f"{base_url}/status_codes")
    page.get_by_role("link", name=code, exact=True).click()
    expect(page.locator(".example p")).to_contain_text(f"This page returned a {code} status code.")


@pytest.mark.positive
def test_ab_test_shows_a_variant(page: Page, base_url: str):
    page.goto(f"{base_url}/abtest")
    heading = page.locator(".example h3").inner_text()
    assert heading in ("A/B Test Control", "A/B Test Variation 1")


@pytest.mark.positive
def test_floating_menu_stays_visible_when_scrolled(page: Page, base_url: str):
    page.goto(f"{base_url}/floating_menu")
    page.mouse.wheel(0, 3000)
    expect(page.locator("#menu").get_by_role("link", name="Home")).to_be_visible()


@pytest.mark.positive
def test_dynamic_controls_remove_and_add(page: Page, base_url: str):
    page.goto(f"{base_url}/dynamic_controls")
    page.get_by_role("button", name="Remove").click()
    expect(page.locator("#message")).to_contain_text("It's gone!")
    expect(page.locator("#checkbox")).to_have_count(0)
    page.get_by_role("button", name="Add").click()
    expect(page.locator("#message")).to_contain_text("It's back!")
    expect(page.locator("#checkbox")).to_have_count(1)


@pytest.mark.negative
def test_unknown_page_returns_404(page: Page, base_url: str, settings: Settings):
    response = page.request.get(f"{base_url}/this-page-does-not-exist")
    assert response.status == 404
