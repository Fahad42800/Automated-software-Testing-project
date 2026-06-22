"""
test_user_input_validator.py
Unit tests for Saleor UserInputValidator.

Each test states what is checked and why it is correct, fulfilling the
Oracle Design requirement of the project guidelines.
"""

import pytest
from user_input_validator import UserInputValidator


class TestUserInputValidator:

    def setup_method(self):
        self.v = UserInputValidator()

    # ── Email ─────────────────────────────────────────
    def test_valid_email_standard(self):
        """Oracle: standard user@domain.tld format must pass."""
        assert self.v.validate_email('customer@saleor.io') is True

    def test_valid_email_with_dots(self):
        """Oracle: dots in local part are valid per RFC 5322."""
        assert self.v.validate_email('john.doe@company.com') is True

    def test_valid_email_plus_alias(self):
        """Oracle: plus-aliasing (user+test@) is a valid email pattern."""
        assert self.v.validate_email('user+test@example.org') is True

    def test_invalid_email_no_at_sign(self):
        """Oracle: missing @ symbol is not a valid email — must fail."""
        assert self.v.validate_email('invalidemail.com') is False

    def test_invalid_email_no_domain(self):
        """Oracle: missing domain after @ is invalid."""
        assert self.v.validate_email('user@') is False

    def test_invalid_email_empty(self):
        """Oracle: empty string can never be a valid email."""
        assert self.v.validate_email('') is False

    # ── Password ──────────────────────────────────────
    def test_valid_password(self):
        """Oracle: 11 chars, has uppercase + digit + symbol — meets all rules."""
        assert self.v.validate_password('Saleor@2026') is True

    def test_valid_password_minimum(self):
        """Oracle (boundary): exactly 8 chars with upper+digit — minimum valid case."""
        assert self.v.validate_password('Abcde123') is True

    def test_password_too_short(self):
        """Oracle: 3-char password is below the 8-char minimum — must fail."""
        assert self.v.validate_password('Ab1') is False

    def test_password_no_uppercase(self):
        """Oracle: password without any uppercase letter must fail."""
        assert self.v.validate_password('saleor123') is False

    def test_password_no_digit(self):
        """Oracle: password without any digit must fail."""
        assert self.v.validate_password('SaleorPass') is False

    def test_password_empty(self):
        """Oracle: empty password must always fail."""
        assert self.v.validate_password('') is False

    def test_password_none(self):
        """Oracle: None input must be handled gracefully and return False."""
        assert self.v.validate_password(None) is False

    # ── Phone ─────────────────────────────────────────
    def test_valid_phone_country_code(self):
        """Oracle: +92 followed by 10 digits is a valid Pakistani mobile number."""
        assert self.v.validate_phone('+923001234567') is True

    def test_valid_phone_local(self):
        """Oracle: 0 followed by 10 digits is a valid local format."""
        assert self.v.validate_phone('03001234567') is True

    def test_invalid_phone_short(self):
        """Oracle: too few digits after prefix must fail."""
        assert self.v.validate_phone('0300123') is False

    def test_invalid_phone_letters(self):
        """Oracle: letters mixed into a phone number must fail."""
        assert self.v.validate_phone('0300ABCD567') is False

    def test_invalid_phone_empty(self):
        """Oracle: empty phone string must fail."""
        assert self.v.validate_phone('') is False

    def test_invalid_phone_none(self):
        """Oracle: None input must be handled gracefully and return False."""
        assert self.v.validate_phone(None) is False

    def test_invalid_phone_with_spaces(self):
        """Oracle: spaces inside the number break the strict pattern — must fail."""
        assert self.v.validate_phone('0300 123 4567') is False
