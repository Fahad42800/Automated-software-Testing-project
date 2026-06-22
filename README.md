# Saleor Commerce — Automated Software Testing Project

**Course:** SE4343 – Automated Software Testing
**Application Under Test:** Saleor Commerce (https://storefront.saleor.io)
**GitHub:** https://github.com/saleor/saleor

## Project Structure

```
saleor_project/
|-- unit/                          # Unit Testing (pytest)
|   |-- cart_calculator.py         # Component under test
|   |-- voucher_validator.py
|   |-- user_input_validator.py
|   |-- test_cart_calculator.py    # 15 unit tests
|   |-- test_voucher_validator.py  # 13 unit tests
|   `-- test_user_input_validator.py # 19 unit tests
|
|-- api/                           # API Testing (GraphQL)
|   |-- helpers.py                 # GraphQL query helpers
|   `-- test_graphql_api.py        # 7 API tests
|
|-- ui/                            # GUI Testing (Selenium WebDriver)
|   |-- pages/                     # Page Object Model
|   |   |-- base_page.py
|   |   |-- login_page.py
|   |   |-- home_page.py
|   |   `-- cart_page.py
|   |-- test_navigation.py
|   |-- test_login.py
|   |-- test_registration.py
|   |-- test_search.py
|   |-- test_cart.py
|   |-- test_voucher.py
|   |-- test_checkout.py
|   `-- test_grid.py               # Selenium Grid parallel tests
|
|-- e2e/                           # End-to-End Testing (Playwright)
|   `-- test_e2e_purchase.py
|
|-- selenium_ide/                  # Selenium IDE recorded tests
|   |-- saleor_login_test.side
|   `-- katalon_search_test.py
|
|-- conftest.py                    # pytest fixtures (WebDriver setup)
|-- pytest.ini                     # pytest configuration
|-- requirements.txt               # Python dependencies
`-- README.md                      # This file
```

## Setup Instructions

```bash
# 1. Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Install Playwright browsers (for E2E tests)
playwright install chromium
```

## Running Tests

```bash
# Run all unit tests
python -m pytest unit/ -v

# Run API tests
python -m pytest api/ -v

# Run UI tests (requires Chrome/Firefox installed)
python -m pytest ui/ -v

# Run E2E tests
python -m pytest e2e/ -v

# Run everything with coverage report
python -m pytest . -v --cov=unit --cov-report=html

# Run Selenium Grid parallel test (requires Grid server running — see report)
python -m pytest ui/test_grid.py -v
```

## Test Summary

| Level         | Tool                 | Test Count |
|---------------|----------------------|------------|
| Unit Testing  | pytest               | 47         |
| API Testing   | requests + pytest    | 7          |
| GUI Testing   | Selenium WebDriver   | 22         |
| Grid Testing  | Selenium Grid 4      | 5          |
| E2E Testing   | Playwright           | 1          |
| **Total**     |                       | **82**     |

All tests passed (82/82) at last execution.

## Application Under Test

Saleor Commerce is a real-world, open-source, production-grade e-commerce
platform written in Python/Django with a GraphQL API. Live storefront
demo: https://storefront.saleor.io
