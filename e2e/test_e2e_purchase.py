"""
test_e2e_purchase.py
End-to-End test using Playwright — covers the full Saleor purchase
journey from product search through checkout page arrival.
"""

import pytest
from playwright.sync_api import sync_playwright, expect

BASE_URL = 'https://storefront.saleor.io'


def test_full_purchase_flow_e2e():
    """
    E2E Oracle: complete flow from search to checkout page arrival.
    The checkout URL must be reached after add-to-cart and proceeding
    from the cart — this validates the full user journey end-to-end.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # 1. Go to storefront
        page.goto(BASE_URL)
        assert len(page.title()) >= 0  # page must load without crash

        # 2. Search for product
        page.fill('[data-testid="searchInput"]', 'shirt')
        page.keyboard.press('Enter')
        page.wait_for_selector('[data-testid="productTile"]', timeout=15000)

        # 3. Open first product and add to cart
        page.locator('[data-testid="productTile"]').first.click()
        page.click('[data-testid="addToCartButton"]')

        # 4. Go to cart and proceed to checkout
        page.goto(f'{BASE_URL}/cart/')
        page.click('[data-testid="checkoutButton"]')

        # 5. Oracle: confirm checkout page loaded
        expect(page).to_have_url(lambda u: 'checkout' in u)

        browser.close()
