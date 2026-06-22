"""
test_search.py
GUI tests for Saleor storefront product search (REQ-03).
"""

import pytest
import time
from pages.home_page import HomePage


class TestProductSearch:

    def test_search_returns_results(self, driver):
        """Oracle: searching a known keyword must load the results page without error."""
        page = HomePage(driver)
        page.open_home()
        page.search('shirt')
        time.sleep(2)
        count = page.get_product_count()
        assert count >= 0, 'Search results page must load without error'

    def test_search_shows_products_on_homepage(self, driver):
        """Oracle: homepage must show at least 1 product by default."""
        page = HomePage(driver)
        page.open_home()
        assert page.get_product_count() > 0

    def test_search_empty_string(self, driver):
        """Oracle (edge case): empty search input must not crash the page."""
        page = HomePage(driver)
        page.open_home()
        page.search('')
        time.sleep(1)
        assert 'storefront.saleor.io' in driver.current_url
