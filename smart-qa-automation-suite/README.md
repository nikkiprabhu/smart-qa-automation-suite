# Smart QA Automation Suite

A modular QA automation framework built with **Python, Playwright, and Pytest**, demonstrating end-to-end web UI testing using the **Page Object Model (POM)**, reusable utilities, HTML reporting, cross-browser execution, and automatic screenshot capture on failure.

Tests run against [SauceDemo](https://www.saucedemo.com/), a public demo e-commerce site built specifically for QA practice.

---

## Features

- **Page Object Model (POM)** — locators and page actions are isolated from test logic (`pages/`)
- **Reusable BasePage** — common Playwright actions (click, fill, wait, assert) written once, inherited everywhere
- **Cross-browser execution** — run the same suite on Chromium, Firefox, or WebKit via a CLI flag
- **HTML reporting** — self-contained report generated automatically after every run (`reports/report.html`)
- **Automatic screenshot on failure** — captured and embedded directly into the HTML report
- **Config-driven** — base URL, test users, and timeouts live in `config/config.json`, not hard-coded in tests
- **Test markers** — `smoke` and `regression` groups so you can run subsets of the suite

---

## Project Structure

```
smart-qa-automation-suite/
├── pages/                  # Page Object Model
│   ├── base_page.py         # Reusable Playwright action wrappers
│   ├── login_page.py        # Login page locators + actions
│   └── products_page.py     # Products page locators + actions
├── tests/
│   ├── conftest.py          # Fixtures: browser setup, screenshot-on-failure hook
│   ├── test_login.py        # Login test scenarios
│   └── test_products.py     # Cart & sorting test scenarios
├── utils/
│   ├── config_reader.py     # Reads config/config.json
│   └── screenshot_helper.py # Saves timestamped screenshots
├── config/
│   └── config.json          # Base URL, test users, timeouts
├── reports/                 # Generated HTML reports (git-ignored)
├── screenshots/             # Generated failure screenshots (git-ignored)
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## Setup (Windows CMD)

```cmd
:: 1. Clone or navigate into the project folder
cd smart-qa-automation-suite

:: 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate

:: 3. Install Python dependencies
pip install -r requirements.txt

:: 4. Install Playwright's browser binaries (Chromium, Firefox, WebKit)
playwright install
```

> macOS/Linux users: replace step 2's activate command with `source venv/bin/activate`

---

## Running Tests

```cmd
:: Run the full suite (default: Chromium, headless)
pytest

:: Run only smoke tests
pytest -m smoke

:: Run only regression tests
pytest -m regression

:: Run on a specific browser
pytest --browser-name=firefox
pytest --browser-name=webkit

:: Run with the browser window visible (useful for debugging)
pytest --headless=false

:: Run a single test file
pytest tests/test_login.py

:: Run a single test by name
pytest tests/test_login.py::test_valid_login

:: Run tests in parallel (4 workers) using pytest-xdist
pytest -n 4
```

After any run, open the HTML report:

```
reports/report.html
```
