"""
conftest.py
-----------
Shared pytest fixtures for the whole suite:
  - --browser-name CLI option to switch between chromium / firefox / webkit
  - a fresh browser + page per test (test isolation)
  - automatic screenshot capture on test failure, attached to the HTML report
"""

import os
import pytest
import pytest_html
from playwright.sync_api import sync_playwright

from utils.config_reader import ConfigReader
from utils.screenshot_helper import take_screenshot


# ---------------------------------------------------------------------------
# CLI option: run tests as
#   pytest --browser-name=firefox
#   pytest --browser-name=webkit
#   pytest --browser-name=chromium   (default)
# ---------------------------------------------------------------------------
def pytest_addoption(parser):
    parser.addoption(
        "--browser-name",
        action="store",
        default="chromium",
        help="Browser to run tests on: chromium, firefox, or webkit",
    )
    parser.addoption(
        "--headless",
        action="store",
        default="true",
        help="Run browser headless: true or false",
    )


@pytest.fixture(scope="session")
def browser_name(request):
    return request.config.getoption("--browser-name")


@pytest.fixture(scope="session")
def is_headless(request):
    return request.config.getoption("--headless").lower() == "true"


@pytest.fixture(scope="function")
def page(browser_name, is_headless):
    """
    Provides a fresh browser + page for EVERY test function.
    Function scope = full test isolation (no shared cookies/state between tests).
    """
    with sync_playwright() as p:
        browser_type = getattr(p, browser_name)
        browser = browser_type.launch(headless=is_headless)
        context = browser.new_context()
        page = context.new_page()

        yield page

        context.close()
        browser.close()


@pytest.fixture(scope="session")
def base_url():
    return ConfigReader.get("base_url")


# ---------------------------------------------------------------------------
# Screenshot on failure — hooks into pytest-html automatically
# ---------------------------------------------------------------------------
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, "extra", [])

    if report.when == "call" and report.failed:
        # "page" fixture must be requested by the failing test for this to work
        page_fixture = item.funcargs.get("page")
        if page_fixture is not None:
            screenshot_path = take_screenshot(page_fixture, item.nodeid)

            # Embed the screenshot directly inside the pytest-html report
            relative_path = os.path.relpath(screenshot_path, os.getcwd())
            extra.append(pytest_html.extras.image(relative_path))
            extra.append(pytest_html.extras.html(
                f'<div><a href="{relative_path}" target="_blank">Open full screenshot</a></div>'
            ))

            print(f"\n[SCREENSHOT SAVED] {screenshot_path}")

    report.extra = extra
