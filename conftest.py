"""
conftest.py
pytest fixtures for WebDriver setup — shared across all UI test files.
"""

import sys
import os
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Make the ui/pages package importable from ui/test_*.py files
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'ui'))

BASE_URL = 'https://storefront.saleor.io'
VALID_EMAIL = 'admin@example.com'
VALID_PASS = 'admin'


def get_chrome_driver(headless=True):
    opts = ChromeOptions()
    if headless:
        opts.add_argument('--headless=new')
    opts.add_argument('--no-sandbox')
    opts.add_argument('--disable-dev-shm-usage')
    opts.add_argument('--window-size=1920,1080')
    drv = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=opts)
    drv.implicitly_wait(10)
    return drv


def get_firefox_driver(headless=True):
    opts = FirefoxOptions()
    if headless:
        opts.add_argument('--headless')
    drv = webdriver.Firefox(service=FirefoxService(GeckoDriverManager().install()), options=opts)
    drv.implicitly_wait(10)
    return drv


@pytest.fixture(scope='function')
def driver():
    drv = get_chrome_driver()
    yield drv
    drv.quit()


@pytest.fixture(scope='function')
def firefox_driver():
    drv = get_firefox_driver()
    yield drv
    drv.quit()


@pytest.fixture(scope='function')
def logged_in_driver():
    drv = get_chrome_driver()
    drv.get(BASE_URL + '/account/login/')
    wait = WebDriverWait(drv, 15)
    wait.until(EC.presence_of_element_located((By.NAME, 'email'))).send_keys(VALID_EMAIL)
    drv.find_element(By.NAME, 'password').send_keys(VALID_PASS)
    drv.find_element(By.CSS_SELECTOR, 'button[type=submit]').click()
    wait.until(EC.url_contains('/account'))
    yield drv
    drv.quit()
