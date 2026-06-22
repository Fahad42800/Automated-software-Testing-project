"""
base_page.py
Base class for the Page Object Model — provides common Selenium helper
methods shared by every page object in this project.
"""

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = 'https://storefront.saleor.io'


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 15)

    def open(self, path='/'):
        self.driver.get(BASE_URL + path)

    def wait_for(self, by, locator):
        return self.wait.until(EC.presence_of_element_located((by, locator)))

    def click(self, by, locator):
        el = self.wait.until(EC.element_to_be_clickable((by, locator)))
        el.click()

    def type_text(self, by, locator, text):
        el = self.wait_for(by, locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, by, locator):
        return self.wait_for(by, locator).text

    def is_element_visible(self, by, locator):
        try:
            self.wait.until(EC.visibility_of_element_located((by, locator)))
            return True
        except Exception:
            return False

    def current_url(self):
        return self.driver.current_url
