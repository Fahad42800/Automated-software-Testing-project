"""
user_input_validator.py
Mirrors saleor/account/validators.py user input validation

Validates user registration inputs for Saleor storefront accounts:
email format, password strength, and Pakistani mobile phone numbers.
"""

import re


class UserInputValidator:
    """Validates user registration inputs for Saleor storefront accounts."""

    def validate_email(self, email: str) -> bool:
        """RFC-5322 inspired email validation (Saleor uses Django EmailValidator)."""
        if not email:
            return False
        pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]{2,}$'
        return bool(re.match(pattern, email.strip()))

    def validate_password(self, password: str) -> bool:
        """
        Saleor minimum password requirements:
          - At least 8 characters
          - At least 1 uppercase letter
          - At least 1 digit
        """
        if not password or len(password) < 8:
            return False
        if not re.search(r'[A-Z]', password):
            return False
        if not re.search(r'[0-9]', password):
            return False
        return True

    def validate_phone(self, phone: str) -> bool:
        """Accepts Pakistani mobile numbers: +92XXXXXXXXXX or 0XXXXXXXXXX."""
        if not phone:
            return False
        pattern = r'^(\+92[0-9]{10}|0[0-9]{10})$'
        return bool(re.match(pattern, phone.strip()))
