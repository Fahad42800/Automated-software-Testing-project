"""
test_cart_calculator.py
Unit tests for Saleor CartCalculator — covers Saleor checkout calculation logic.

Each test states what is checked (the assertion) and why it is correct
(the docstring), per the Oracle Design requirements of this project.
"""

import pytest
from decimal import Decimal
from cart_calculator import CartCalculator


class TestCartCalculator:

    def setup_method(self):
        self.calc = CartCalculator()
        # Sample cart lines matching Saleor's checkout line structure
        self.items = [
            {'unit_price': 1000, 'quantity': 2},   # Rs. 2,000
            {'unit_price': 500,  'quantity': 1},   # Rs. 500
        ]  # subtotal = Rs. 2,500

    # ──────────────────────────────────────────────
    # Normal / Positive Test Cases
    # ──────────────────────────────────────────────

    def test_subtotal_correct(self):
        """Oracle: subtotal = sum(price * qty). Expected: 2500"""
        assert self.calc.calculate_subtotal(self.items) == Decimal('2500')

    def test_percentage_discount_10(self):
        """Oracle: 2500 * 0.90 = 2250.00"""
        result = self.calc.apply_voucher_discount(
            Decimal('2500'), 'PERCENTAGE', Decimal('10'))
        assert result == Decimal('2250.00')

    def test_discount_zero_percent(self):
        """Oracle: 0% off must leave subtotal unchanged."""
        result = self.calc.apply_voucher_discount(
            Decimal('2500'), 'PERCENTAGE', Decimal('0'))
        assert result == Decimal('2500.00')

    def test_discount_100_percent(self):
        """Oracle: 100% off must reduce total to zero."""
        result = self.calc.apply_voucher_discount(
            Decimal('2500'), 'PERCENTAGE', Decimal('100'))
        assert result == Decimal('0.00')

    def test_fixed_discount_300(self):
        """Oracle: 2500 - 300 = 2200 (fixed amount subtraction)"""
        result = self.calc.apply_voucher_discount(
            Decimal('2500'), 'FIXED', Decimal('300'))
        assert result == Decimal('2200')

    def test_fixed_exceeds_subtotal_clamps_zero(self):
        """Oracle (invariant): discount > subtotal must clamp to 0, never go negative."""
        result = self.calc.apply_voucher_discount(
            Decimal('100'), 'FIXED', Decimal('500'))
        assert result == Decimal('0.00')

    def test_tax_default_rate(self):
        """Oracle: 2250 * 0.17 = 382.50 (17% GST)"""
        result = self.calc.calculate_tax(Decimal('2250'))
        assert result == Decimal('382.50')

    def test_custom_tax_rate(self):
        """Oracle: 2000 * 0.05 = 100.00 (custom 5% tax rate)"""
        result = self.calc.calculate_tax(Decimal('2000'), Decimal('0.05'))
        assert result == Decimal('100.00')

    def test_grand_total_with_voucher(self):
        """Oracle: (2500 - 10%) + 17% tax = 2250 + 382.50 = 2632.50"""
        result = self.calc.calculate_total(self.items, 'PERCENTAGE', Decimal('10'))
        assert result == Decimal('2632.50')

    def test_grand_total_no_discount(self):
        """Oracle: 2500 + 17% tax = 2925.00"""
        result = self.calc.calculate_total(self.items)
        assert result == Decimal('2925.00')

    def test_empty_cart(self):
        """Oracle: empty cart subtotal must be 0 (edge case)."""
        assert self.calc.calculate_subtotal([]) == 0

    def test_single_item_cart(self):
        """Oracle: single-line cart subtotal = price * quantity."""
        assert self.calc.calculate_subtotal(
            [{'unit_price': 999, 'quantity': 1}]) == 999

    # ──────────────────────────────────────────────
    # Negative Test Cases
    # ──────────────────────────────────────────────

    def test_negative_percentage_raises(self):
        """Oracle: ValueError must be raised for invalid (negative) discount."""
        with pytest.raises(ValueError):
            self.calc.apply_voucher_discount(Decimal('2500'), 'PERCENTAGE', Decimal('-1'))

    def test_over_100_percentage_raises(self):
        """Oracle: ValueError must be raised when discount exceeds 100%."""
        with pytest.raises(ValueError):
            self.calc.apply_voucher_discount(Decimal('2500'), 'PERCENTAGE', Decimal('101'))

    def test_negative_fixed_raises(self):
        """Oracle: ValueError must be raised for a negative fixed discount."""
        with pytest.raises(ValueError):
            self.calc.apply_voucher_discount(Decimal('2500'), 'FIXED', Decimal('-100'))

    def test_unknown_discount_type_raises(self):
        """Oracle: ValueError must be raised for an unsupported discount type."""
        with pytest.raises(ValueError, match='Unknown discount type'):
            self.calc.apply_voucher_discount(Decimal('2500'), 'FREE_SHIPPING', Decimal('0'))

    # ──────────────────────────────────────────────
    # Property-Based / Invariant Test
    # ──────────────────────────────────────────────

    def test_cart_total_invariant_never_negative(self):
        """Property-based oracle: total must always be >= 0, regardless of discount size."""
        result = self.calc.calculate_total(self.items, 'PERCENTAGE', Decimal('100'))
        assert result >= Decimal('0.00')
