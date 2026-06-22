"""
home_page.py
Page Object for the Saleor storefront homepage — product listing and search.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from pages.base_page import BasePage


class HomePage(BasePage):
    SEARCH_INPUT = (By.CSS_SELECTOR, 'input[placeholder*="Search"]')
    PRODUCT_TILE = (By.CSS_SELECTOR, '[data-testid="productTile"]')
    NAV_HOME = (By.CSS_SELECTOR, 'a[href="/"]')
    CART_ICON = (By.CSS_SELECTOR, '[data-testid="cartIcon"]')
    CART_BADGE = (By.CSS_SELECTOR, '[data-testid="cartBadge"]')

    def open_home(self):
        self.open('/')

    def search(self, keyword):
        el = self.wait_for(*self.SEARCH_INPUT)
        el.clear()
        el.send_keys(keyword)
        el.send_keys(Keys.RETURN)

    def get_product_count(self):
        products = self.driver.find_elements(*self.PRODUCT_TILE)
        return len(products)

    def click_first_product(self):
        self.click(*self.PRODUCT_TILE)

    def get_cart_count(self):
        try:
            return int(self.get_text(*self.CART_BADGE))
        except Exception:
            return 0
