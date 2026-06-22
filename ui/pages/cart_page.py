"""
cart_page.py
Page Object for the Saleor storefront shopping cart page.
"""

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class CartPage(BasePage):
    QTY_INPUT = (By.CSS_SELECTOR, 'input[data-testid="quantityInput"]')
    REMOVE_BTN = (By.CSS_SELECTOR, '[data-testid="deleteButton"]')
    SUBTOTAL = (By.CSS_SELECTOR, '[data-testid="subtotalPrice"]')
    VOUCHER_INPUT = (By.CSS_SELECTOR, 'input[data-testid="promoCodeInput"]')
    APPLY_VOUCHER = (By.CSS_SELECTOR, 'button[data-testid="applyPromoCode"]')
    DISCOUNT_ROW = (By.CSS_SELECTOR, '[data-testid="discountRow"]')
    CHECKOUT_BTN = (By.CSS_SELECTOR, '[data-testid="checkoutButton"]')
    EMPTY_MSG = (By.CSS_SELECTOR, '[data-testid="emptyCart"]')

    def open_cart(self):
        self.open('/cart/')

    def set_quantity(self, value):
        self.type_text(*self.QTY_INPUT, str(value))

    def remove_item(self):
        self.click(*self.REMOVE_BTN)

    def apply_voucher(self, code):
        self.type_text(*self.VOUCHER_INPUT, code)
        self.click(*self.APPLY_VOUCHER)

    def is_discount_visible(self):
        return self.is_element_visible(*self.DISCOUNT_ROW)

    def get_subtotal(self):
        return self.get_text(*self.SUBTOTAL)

    def proceed_to_checkout(self):
        self.click(*self.CHECKOUT_BTN)
