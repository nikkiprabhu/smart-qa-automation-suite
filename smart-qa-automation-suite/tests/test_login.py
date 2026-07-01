"""
test_login.py
--------------
End-to-end tests for the login flow, covering positive, negative,
and locked-account scenarios.
"""

import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utils.config_reader import ConfigReader


@pytest.mark.smoke
def test_valid_login(page, base_url):
    """A valid user should land on the Products page after login."""
    user = ConfigReader.get_user("valid_user")

    login_page = LoginPage(page)
    login_page.open(base_url)
    login_page.login(user["username"], user["password"])

    products_page = ProductsPage(page)
    assert products_page.get_page_title() == "Products"


@pytest.mark.regression
def test_invalid_login_shows_error(page, base_url):
    """An invalid username/password should show an error message and stay on login page."""
    user = ConfigReader.get_user("invalid_user")

    login_page = LoginPage(page)
    login_page.open(base_url)
    login_page.login(user["username"], user["password"])

    error_text = login_page.get_error_message()
    assert "Username and password do not match" in error_text


@pytest.mark.regression
def test_locked_out_user_shows_error(page, base_url):
    """A locked-out user should be blocked with a clear error message."""
    user = ConfigReader.get_user("locked_user")

    login_page = LoginPage(page)
    login_page.open(base_url)
    login_page.login(user["username"], user["password"])

    error_text = login_page.get_error_message()
    assert "locked out" in error_text.lower()


@pytest.mark.regression
def test_empty_credentials_shows_error(page, base_url):
    """Submitting the login form with no credentials should show a validation error."""
    login_page = LoginPage(page)
    login_page.open(base_url)
    login_page.login("", "")

    error_text = login_page.get_error_message()
    assert "Username is required" in error_text
