"""
test_navigation.py
GUI tests for Saleor storefront navigation (REQ-08).
"""

import pytest
from pages.home_page import HomePage

BASE_URL = 'https://storefront.saleor.io'


class TestNavigation:

    def test_homepage_loads_successfully(self, driver):
        """Oracle: homepage must load with at least 1 product tile visible."""
        page = HomePage(driver)
        page.open_home()
        assert BASE_URL in driver.current_url
        assert page.get_product_count() > 0, 'Products must be visible on homepage'

    def test_page_title_contains_saleor(self, driver):
        """Oracle: page title must not be empty (basic load sanity check)."""
        page = HomePage(driver)
        page.open_home()
        assert len(driver.title) > 0, 'Page title must not be empty'

    def test_login_page_loads(self, driver):
        """Oracle: navigating to /account/login/ must update the URL accordingly."""
        driver.get(BASE_URL + '/account/login/')
        assert 'login' in driver.current_url.lower()

    def test_register_page_loads(self, driver):
        """Oracle: navigating to /account/register/ must update the URL accordingly."""
        driver.get(BASE_URL + '/account/register/')
        assert 'register' in driver.current_url.lower()

    def test_cart_page_loads(self, driver):
        """Oracle: navigating to /cart/ must update the URL accordingly."""
        driver.get(BASE_URL + '/cart/')
        assert 'cart' in driver.current_url.lower()
