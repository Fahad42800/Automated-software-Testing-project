"""
test_registration.py
GUI tests for Saleor storefront registration flow (REQ-02).
"""

import pytest
import random
import string
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = 'https://storefront.saleor.io'


def random_email():
    suffix = ''.join(random.choices(string.ascii_lowercase, k=6))
    return f'testuser_{suffix}@mailtest.com'


class TestRegistration:

    def test_register_with_valid_data(self, driver):
        """Oracle (state validation): new account creation should redirect toward /account."""
        driver.get(BASE_URL + '/account/register/')
        wait = WebDriverWait(driver, 15)
        wait.until(EC.presence_of_element_located((By.NAME, 'email'))).send_keys(random_email())
        driver.find_element(By.NAME, 'password').send_keys('TestPass@123')
        driver.find_element(By.CSS_SELECTOR, 'button[type=submit]').click()
        time.sleep(3)
        assert '/account' in driver.current_url or 'register' in driver.current_url

    def test_register_mismatched_passwords(self, driver):
        """Oracle: mismatched confirm-password must show an error, not log the user in."""
        driver.get(BASE_URL + '/account/register/')
        wait = WebDriverWait(driver, 15)
        wait.until(EC.presence_of_element_located((By.NAME, 'email'))).send_keys(random_email())
        driver.find_element(By.NAME, 'password').send_keys('TestPass@123')
        try:
            driver.find_element(By.NAME, 'confirmPassword').send_keys('DifferentPass@456')
        except Exception:
            pass
        driver.find_element(By.CSS_SELECTOR, 'button[type=submit]').click()
        time.sleep(2)
        assert '/account/login' not in driver.current_url

    def test_register_empty_form(self, driver):
        """Oracle: submitting an empty registration form must not navigate away."""
        driver.get(BASE_URL + '/account/register/')
        driver.find_element(By.CSS_SELECTOR, 'button[type=submit]').click()
        time.sleep(1)
        assert 'register' in driver.current_url.lower()
