"""
login_page.py
Page Object for the Saleor storefront login page.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    # Locators
    EMAIL_INPUT = (By.NAME, 'email')
    PASSWORD_INPUT = (By.NAME, 'password')
    SUBMIT_BTN = (By.CSS_SELECTOR, 'button[type="submit"]')
    ERROR_MSG = (By.CSS_SELECTOR, '[data-testid="fieldError"]')
    ACCOUNT_MENU = (By.CSS_SELECTOR, '[data-testid="accountMenuLink"]')

    def open_login(self):
        self.open('/account/login/')

    def login(self, email, password):
        self.type_text(*self.EMAIL_INPUT, email)
        self.type_text(*self.PASSWORD_INPUT, password)
        self.click(*self.SUBMIT_BTN)

    def is_logged_in(self):
        return '/account' in self.current_url()

    def get_error(self):
        return self.get_text(*self.ERROR_MSG) if self.is_element_visible(*self.ERROR_MSG) else ''
