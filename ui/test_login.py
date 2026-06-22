"""
test_login.py
GUI tests for Saleor storefront login flow (REQ-01).
"""

import pytest
import time
from pages.login_page import LoginPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

VALID_EMAIL = 'admin@example.com'
VALID_PASS = 'admin'


class TestLogin:

    def test_valid_login_redirects_to_account(self, driver):
        """Oracle (state validation): after valid login, URL must contain /account."""
        page = LoginPage(driver)
        page.open_login()
        page.login(VALID_EMAIL, VALID_PASS)
        wait = WebDriverWait(driver, 15)
        wait.until(EC.url_contains('/account'))
        assert '/account' in driver.current_url

    def test_invalid_password_stays_on_login(self, driver):
        """Oracle: wrong password must NOT redirect — user stays on login page."""
        page = LoginPage(driver)
        page.open_login()
        page.login(VALID_EMAIL, 'wrongpassword999')
        time.sleep(2)
        assert '/account' not in driver.current_url

    def test_empty_email_prevents_submit(self, driver):
        """Oracle: form must not submit with empty email — URL stays on login."""
        page = LoginPage(driver)
        page.open_login()
        page.login('', VALID_PASS)
        assert 'login' in driver.current_url.lower()

    def test_empty_password_prevents_submit(self, driver):
        """Oracle: form must not submit with empty password — URL stays on login."""
        page = LoginPage(driver)
        page.open_login()
        page.login(VALID_EMAIL, '')
        assert 'login' in driver.current_url.lower()

    def test_invalid_email_format(self, driver):
        """Oracle: email without '@' must fail browser-level validation, no redirect."""
        page = LoginPage(driver)
        page.open_login()
        page.login('notanemail', VALID_PASS)
        assert '/account' not in driver.current_url
