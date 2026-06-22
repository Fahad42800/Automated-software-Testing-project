"""
test_grid.py
Selenium Grid parallel test — runs the Saleor login test on Chrome and
Firefox simultaneously via a Selenium Grid 4 Standalone server.

PREREQUISITE: Selenium Grid must be running locally before this test executes:
    java -jar selenium-server-4.x.x.jar standalone
    (Grid console available at http://localhost:4444/ui)
"""

import pytest
import threading
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

GRID_URL = 'http://localhost:4444'
BASE_URL = 'https://storefront.saleor.io'
TEST_EMAIL = 'admin@example.com'
TEST_PASS = 'admin'
results = {}


def run_login_on_browser(browser_name):
    """Run the Saleor login test on the specified browser via Selenium Grid."""
    driver = None
    try:
        if browser_name == 'chrome':
            opts = ChromeOptions()
            opts.add_argument('--headless=new')
            opts.add_argument('--no-sandbox')
            driver = webdriver.Remote(command_executor=GRID_URL, options=opts)
        elif browser_name == 'firefox':
            opts = FirefoxOptions()
            opts.add_argument('--headless')
            driver = webdriver.Remote(command_executor=GRID_URL, options=opts)

        driver.get(BASE_URL + '/account/login/')
        wait = WebDriverWait(driver, 20)
        wait.until(EC.presence_of_element_located((By.NAME, 'email'))).send_keys(TEST_EMAIL)
        driver.find_element(By.NAME, 'password').send_keys(TEST_PASS)
        driver.find_element(By.CSS_SELECTOR, 'button[type=submit]').click()
        time.sleep(3)
        passed = '/account' in driver.current_url
        results[browser_name] = 'PASSED' if passed else 'FAILED'
    except Exception as e:
        results[browser_name] = f'ERROR: {str(e)}'
    finally:
        if driver:
            driver.quit()


@pytest.mark.grid
def test_login_parallel_on_chrome_and_firefox():
    """
    Selenium Grid Parallel Test.
    Run the Saleor login test simultaneously on Chrome and Firefox.
    Oracle: both browsers must redirect to /account after a valid login.
    """
    threads = [
        threading.Thread(target=run_login_on_browser, args=('chrome',)),
        threading.Thread(target=run_login_on_browser, args=('firefox',)),
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()

    print(f'\nGrid Results: {results}')
    assert results.get('chrome') == 'PASSED', f"Chrome failed: {results.get('chrome')}"
    assert results.get('firefox') == 'PASSED', f"Firefox failed: {results.get('firefox')}"
