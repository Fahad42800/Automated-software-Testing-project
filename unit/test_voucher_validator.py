"""
test_voucher_validator.py
Unit tests for Saleor VoucherValidator.

Each test states what is checked and why it is correct, fulfilling the
Oracle Design requirement of the project guidelines.
"""

import pytest
from datetime import date
from decimal import Decimal
from voucher_validator import VoucherValidator


class TestVoucherValidator:

    def setup_method(self):
        self.v = VoucherValidator()

    # ── Voucher Code Format ───────────────────────────
    def test_valid_voucher_code(self):
        """Oracle: 6-char alphanumeric code is valid."""
        assert self.v.is_code_valid('SAVE20') is True

    def test_valid_long_code(self):
        """Oracle: 14-char alphanumeric code (within 4-20 range) is valid."""
        assert self.v.is_code_valid('SUMMERSALE2026') is True

    def test_invalid_code_too_short(self):
        """Oracle: 2-char code is below the 4-char minimum — invalid."""
        assert self.v.is_code_valid('AB') is False

    def test_invalid_code_with_special_chars(self):
        """Oracle: non-alphanumeric characters (dash) make the code invalid."""
        assert self.v.is_code_valid('SAVE-20') is False

    def test_empty_code_invalid(self):
        """Oracle: empty string can never be a valid voucher code."""
        assert self.v.is_code_valid('') is False

    # ── Usage Limit ────────────────────────────────────
    def test_within_usage_limit(self):
        """Oracle: used (5) < limit (10) → voucher still usable."""
        assert self.v.is_within_usage_limit(used=5, limit=10) is True

    def test_usage_limit_reached(self):
        """Oracle (boundary): used == limit → voucher exhausted, not usable."""
        assert self.v.is_within_usage_limit(used=10, limit=10) is False

    def test_no_usage_limit(self):
        """Oracle: limit=None means unlimited usage — always usable."""
        assert self.v.is_within_usage_limit(used=999, limit=None) is True

    # ── Date Validity ──────────────────────────────────
    def test_date_within_validity_window(self):
        """Oracle: today falls strictly between start and end dates — valid."""
        assert self.v.is_date_valid(
            start_date=date(2026, 1, 1),
            end_date=date(2026, 12, 31),
            today=date(2026, 5, 22)
        ) is True

    def test_voucher_not_started_yet(self):
        """Oracle: today is before start_date — voucher not yet active."""
        assert self.v.is_date_valid(
            start_date=date(2026, 6, 1),
            end_date=None,
            today=date(2026, 5, 22)
        ) is False

    def test_voucher_expired(self):
        """Oracle: today is after end_date — voucher has expired."""
        assert self.v.is_date_valid(
            start_date=date(2025, 1, 1),
            end_date=date(2025, 12, 31),
            today=date(2026, 5, 22)
        ) is False

    def test_no_expiry_always_valid(self):
        """Oracle: end_date=None means the voucher never expires."""
        assert self.v.is_date_valid(
            start_date=date(2024, 1, 1),
            end_date=None,
            today=date(2026, 5, 22)
        ) is True

    # ── Minimum Order ──────────────────────────────────
    def test_meets_minimum_order(self):
        """Oracle: subtotal (2500) >= minimum (1000) — requirement met."""
        assert self.v.meets_minimum_order(
            Decimal('2500'), Decimal('1000')) is True

    def test_does_not_meet_minimum_order(self):
        """Oracle: subtotal (500) < minimum (1000) — requirement not met."""
        assert self.v.meets_minimum_order(
            Decimal('500'), Decimal('1000')) is False
