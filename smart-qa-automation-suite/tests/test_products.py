"""
test_products.py
-----------------
End-to-end tests for the Products page: cart behavior and sorting.
Each test logs in fresh via the login_setup fixture below to stay
independent (no shared state between tests).
"""

import pytest
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utils.config_reader import ConfigReader


@pytest.fixture
def products_page(page, base_url):
    """Logs in as a valid user and returns a ready-to-use ProductsPage."""
    user = ConfigReader.get_user("valid_user")
    login_page = LoginPage(page)
    login_page.open(base_url)
    login_page.login(user["username"], user["password"])
    return ProductsPage(page)


@pytest.mark.smoke
def test_products_page_lists_items(products_page):
    """Products page should list more than one item after login."""
    assert products_page.get_products_count() > 0


@pytest.mark.regression
def test_add_product_to_cart_updates_badge(products_page):
    """Adding a product should increment the cart badge count to 1."""
    products_page.add_first_product_to_cart()
    assert products_page.get_cart_count() == "1"


@pytest.mark.regression
def test_sort_products_price_low_to_high(products_page):
    """Sorting by 'Price (low to high)' should return an ascending price list."""
    products_page.sort_products("lohi")
    prices = products_page.get_all_prices()
    assert prices == sorted(prices)


@pytest.mark.regression
def test_sort_products_price_high_to_low(products_page):
    """Sorting by 'Price (high to low)' should return a descending price list."""
    products_page.sort_products("hilo")
    prices = products_page.get_all_prices()
    assert prices == sorted(prices, reverse=True)


@pytest.mark.regression
def test_deliberately_failing_for_screenshot_demo(products_page):
    """
    Intentionally-failing test to demonstrate automatic screenshot capture
    on failure. Safe to delete once you've seen it work in the report.
    """
    assert products_page.get_products_count() == 999
