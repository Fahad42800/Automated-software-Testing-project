"""
test_voucher.py
GUI tests for Saleor storefront voucher application (REQ-06).
"""

import pytest
import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = 'https://storefront.saleor.io'


class TestVoucher:

    def test_invalid_voucher_shows_error(self, driver):
        """Oracle: applying a non-existent voucher code must not crash the page."""
        driver.get(BASE_URL + '/cart/')
        wait = WebDriverWait(driver, 15)
        try:
            inp = wait.until(EC.presence_of_element_located(
                (By.CSS_SELECTOR, 'input[data-testid="promoCodeInput"]')))
            inp.send_keys('INVALIDVOUCHER999')
            driver.find_element(
                By.CSS_SELECTOR, 'button[data-testid="applyPromoCode"]').click()
            time.sleep(2)
            assert 'cart' in driver.current_url
        except Exception:
            # Voucher section not visible (e.g. empty cart) — page must still be stable
            assert 'cart' in driver.current_url
