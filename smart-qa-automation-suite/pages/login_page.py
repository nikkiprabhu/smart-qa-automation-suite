"""
login_page.py
--------------
Page Object for the SauceDemo login page.
Only locators + actions that belong to THIS page live here.
"""

from pages.base_page import BasePage


class LoginPage(BasePage):
    # ---------- Locators ----------
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"

    # ---------- Actions ----------
    def open(self, base_url: str):
        self.goto(base_url)

    def login(self, username: str, password: str):
        self.fill(self.USERNAME_INPUT, username)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        self.wait_for_element(self.ERROR_MESSAGE)
        return self.get_text(self.ERROR_MESSAGE)
