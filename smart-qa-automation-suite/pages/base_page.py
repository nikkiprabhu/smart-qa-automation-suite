"""
base_page.py
------------
Every Page Object inherits from BasePage. It wraps common Playwright
actions (click, type, get text, wait, assert visible) in one place so:
  1. Page objects stay short and readable.
  2. If we ever need to change how we click/wait everywhere, we change
     it in ONE file instead of every page object.
"""

import re
from playwright.sync_api import Page, expect


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    # ---------- Navigation ----------
    def goto(self, url: str):
        self.page.goto(url)

    def get_title(self) -> str:
        return self.page.title()

    def get_current_url(self) -> str:
        return self.page.url

    # ---------- Actions ----------
    def click(self, locator: str):
        self.page.locator(locator).click()

    def fill(self, locator: str, text: str):
        field = self.page.locator(locator)
        field.click()
        field.fill(text)

    def get_text(self, locator: str) -> str:
        return self.page.locator(locator).inner_text()

    def is_visible(self, locator: str) -> bool:
        return self.page.locator(locator).is_visible()

    # ---------- Waits ----------
    def wait_for_element(self, locator: str, timeout: int = 10000):
        self.page.locator(locator).wait_for(state="visible", timeout=timeout)

    # ---------- Assertions (wrapping Playwright's auto-retry expect) ----------
    def assert_visible(self, locator: str):
        expect(self.page.locator(locator)).to_be_visible()

    def assert_text(self, locator: str, expected_text: str):
        expect(self.page.locator(locator)).to_have_text(expected_text)

    def assert_url_contains(self, partial_url: str):
        expect(self.page).to_have_url(re.compile(re.escape(partial_url)))
