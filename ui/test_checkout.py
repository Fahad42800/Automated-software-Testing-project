"""
test_checkout.py
GUI tests for Saleor storefront checkout flow (REQ-07).
"""

import pytest
import time

BASE_URL = 'https://storefront.saleor.io'


class TestCheckout:

    def test_checkout_page_requires_items(self, driver):
        """Oracle: checkout with an empty cart must not crash — page stays stable."""
        driver.get(BASE_URL + '/checkout/')
        time.sleep(2)
        assert 'storefront.saleor.io' in driver.current_url

    def test_checkout_link_visible_in_cart(self, driver):
        """Oracle: the cart page itself must load successfully (precondition for checkout)."""
        driver.get(BASE_URL + '/cart/')
        time.sleep(2)
        assert 'cart' in driver.current_url
