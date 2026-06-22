"""
cart_calculator.py
Cart calculation logic mirroring saleor/checkout/calculations.py

This module implements the core monetary calculations used by the Saleor
shopping cart: subtotal, voucher discount application, tax, and grand total.
Decimal arithmetic with explicit rounding is used throughout to avoid the
floating-point precision errors that plague naive float-based calculations.
"""

from decimal import Decimal, ROUND_HALF_UP


class CartCalculator:
    """Handles monetary calculations for a Saleor shopping cart."""

    DEFAULT_TAX_RATE = Decimal('0.17')  # 17% standard GST rate

    def calculate_subtotal(self, lines: list) -> Decimal:
        """Sum of (unit_price * quantity) for all cart lines."""
        return sum(
            Decimal(str(line['unit_price'])) * int(line['quantity'])
            for line in lines
        )

    def apply_voucher_discount(self, subtotal: Decimal,
                                discount_type: str,
                                discount_value: Decimal) -> Decimal:
        """
        Apply a Saleor-style voucher discount.
        discount_type: 'PERCENTAGE' | 'FIXED'
        """
        if discount_type == 'PERCENTAGE':
            if not (Decimal('0') <= discount_value <= Decimal('100')):
                raise ValueError('Percentage discount must be between 0 and 100')
            return (subtotal * (1 - discount_value / 100)).quantize(
                Decimal('0.01'), rounding=ROUND_HALF_UP
            )
        elif discount_type == 'FIXED':
            if discount_value < 0:
                raise ValueError('Fixed discount cannot be negative')
            return max(Decimal('0.00'), subtotal - discount_value)
        else:
            raise ValueError(f'Unknown discount type: {discount_type}')

    def calculate_tax(self, amount: Decimal,
                       tax_rate: Decimal = None) -> Decimal:
        """Calculate tax on a given amount using Saleor TaxConfiguration rate."""
        rate = tax_rate if tax_rate is not None else self.DEFAULT_TAX_RATE
        return (amount * rate).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)

    def calculate_total(self, lines: list,
                         discount_type: str = None,
                         discount_value: Decimal = Decimal('0')) -> Decimal:
        """
        Calculate grand total:
           subtotal  ->  apply voucher  ->  add tax  ->  grand total
        """
        subtotal = self.calculate_subtotal(lines)
        if discount_type:
            after_discount = self.apply_voucher_discount(
                subtotal, discount_type, discount_value
            )
        else:
            after_discount = subtotal
        tax = self.calculate_tax(after_discount)
        return (after_discount + tax).quantize(
            Decimal('0.01'), rounding=ROUND_HALF_UP
        )
