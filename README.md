# Playwright UI test suite (Python + pytest)

> **Note:** this is a sample project I wrote to demonstrate test framework structure and practice. It runs against a public demo target only. It is not employer work, not a production deliverable, and contains no proprietary code or data.

A small Playwright suite against the public practice site [the-internet.herokuapp.com](https://the-internet.herokuapp.com). It shows page objects, role and label based locators, auto-waiting assertions and trace capture in CI.

## What it covers
- Login: valid, wrong password, wrong username (parametrised), logout
- UI behaviour: checkboxes, dropdown, delayed element (dynamic loading), JavaScript alert, add and remove elements

## Structure
```
pages/        page objects (LoginPage)
tests/        test modules
conftest.py   shared fixtures (base URL)
.github/      CI workflow with trace upload on failure
```

## Run it
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest                          # headless
pytest --headed                 # watch it run
pytest --tracing on             # write traces to test-results/
```

## Design notes
- Locators prefer roles and labels over CSS, so tests read like user actions.
- Assertions use `expect(...)`, which retries until the condition holds. No fixed sleeps.
- The credentials used are the public demo ones printed on the site's login page.
- The target is a shared practice site and can be slow. The one delayed-element test has a longer timeout for that reason.
