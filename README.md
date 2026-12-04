# Playwright UI test framework (Python + pytest)

> **Note:** this is a sample project I wrote to demonstrate test framework structure and practice. It runs against a public demo target only ([the-internet.herokuapp.com](https://the-internet.herokuapp.com)). It is not employer work, not a production deliverable, and contains no proprietary code or data.

Playwright for Python with pytest: page objects, auto-waiting assertions, data-driven tests, environment-based configuration, HTML report, traces and screenshots on failure, and CI with a lint gate.

## What it covers (44 tests)
| Area | Cases |
|---|---|
| Login | valid login (positive); wrong password, unknown user, empty fields, SQL-like input, secure page without login, missing username or password (negative), data from `tests/data/login_cases.json`; logout |
| UI behaviour | checkboxes, dropdown options, delayed element (dynamic loading), JS alert / confirm accept and dismiss / prompt text, add and remove elements, hover caption, key presses, dynamic controls (remove and add a checkbox) |
| Pages | data table headers and rows, new window, nested frames, iframe editor content, file upload, file download, drag and drop between columns, right-click context menu, notification message, number input (typing and arrow keys), forgot-password confirmation, status code pages (200 / 301 / 404 / 500), A/B test variant, floating menu after scrolling |
| HTTP | basic auth with credentials, 401 without them, unknown page returns 404 |

Markers: `smoke`, `positive`, `negative`.

## Structure
```
config.py          typed settings from environment variables (.env supported)
.env.example       copy to .env; public demo credentials, none are hardcoded in tests
conftest.py        settings and base_url fixtures
pages/             page objects (LoginPage)
tests/             test modules, tests/data/ holds test data
pyproject.toml     ruff settings
requirements*.txt  pinned runtime and dev dependencies
Makefile           install, test, smoke, lint, format
.github/workflows  CI: lint job, then test job, artifacts uploaded
```

## Run it
Needs Python 3.10+.
```bash
python -m venv .venv && source .venv/bin/activate
make install
playwright install chromium
cp .env.example .env
make test         # everything
make smoke        # smoke subset
make lint
pytest --headed   # watch the browser
```

## Reporting and failure evidence
`reports/report.html` is a self-contained pytest-html report. On a failed test Playwright keeps a screenshot and a trace (`reports/artifacts/`); open a trace with `playwright show-trace <trace.zip>`. CI uploads the whole `reports/` folder on every run.

## Design notes
- No sleeps. Playwright's auto-waiting and `expect(...)` assertions retry until the condition holds.
- Locators use labels and roles first, which is how a user finds the element.
- Each test gets a fresh browser context, so tests are independent.
