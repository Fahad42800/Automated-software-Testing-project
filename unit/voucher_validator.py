"""
voucher_validator.py
Mirrors saleor/discount/utils/voucher.py validation logic

Validates Saleor-style voucher codes against format rules, usage limits,
validity date windows, and minimum order requirements before they are
applied to a checkout.
"""

from datetime import date
from decimal import Decimal


class VoucherValidator:
    """Validates Saleor-style voucher codes before applying them to a checkout."""

    def is_code_valid(self, code: str) -> bool:
        """Voucher code must be 4-20 alphanumeric characters."""
        return bool(code) and code.isalnum() and 4 <= len(code) <= 20

    def is_within_usage_limit(self, used: int, limit) -> bool:
        """Return True if voucher can still be used (limit=None means unlimited)."""
        if limit is None:
            return True
        return used < limit

    def is_date_valid(self, start_date: date,
                       end_date,
                       today: date = None) -> bool:
        """Check if today falls within the voucher validity window."""
        check_date = today or date.today()
        if check_date < start_date:
            return False
        if end_date is not None and check_date > end_date:
            return False
        return True

    def meets_minimum_order(self, subtotal: Decimal,
                             minimum: Decimal) -> bool:
        """Saleor vouchers can require a minimum order value."""
        return subtotal >= minimum
