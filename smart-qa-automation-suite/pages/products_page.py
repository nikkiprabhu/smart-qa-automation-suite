"""
products_page.py
-----------------
Page Object for the SauceDemo Products / Inventory page (shown after login).
"""

from pages.base_page import BasePage


class ProductsPage(BasePage):
    # ---------- Locators ----------
    PAGE_TITLE = ".title"
    INVENTORY_ITEMS = ".inventory_item"
    ADD_TO_CART_BUTTON = "#add-to-cart-sauce-labs-backpack"
    CART_BADGE = ".shopping_cart_badge"
    SORT_DROPDOWN = "[data-test='product-sort-container']"
    ITEM_PRICES = ".inventory_item_price"

    # ---------- Actions ----------
    def get_page_title(self) -> str:
        return self.get_text(self.PAGE_TITLE)

    def get_products_count(self) -> int:
        return self.page.locator(self.INVENTORY_ITEMS).count()

    def add_first_product_to_cart(self):
        self.click(self.ADD_TO_CART_BUTTON)

    def get_cart_count(self) -> str:
        return self.get_text(self.CART_BADGE)

    def sort_products(self, value: str):
        self.page.locator(self.SORT_DROPDOWN).select_option(value)

    def get_all_prices(self) -> list:
        prices = self.page.locator(self.ITEM_PRICES).all_inner_texts()
        return [float(p.replace("$", "")) for p in prices]
