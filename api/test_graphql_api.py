"""
test_graphql_api.py
API tests for the Saleor Commerce GraphQL endpoint.

Each test documents what is checked and why it is correct — fulfilling
the Oracle Design requirement (API response validation: status codes,
schema, and business-rule correctness).
"""

import pytest
from helpers import gql, CHANNEL

PRODUCTS_QUERY = '''
  query Products($channel: String!) {
    products(first: 5, channel: $channel) {
      edges { node { id name } }
    }
  }
'''

SEARCH_QUERY = '''
  query Search($channel: String!, $q: String!) {
    products(first: 5, channel: $channel, filter: { search: $q }) {
      edges { node { id name } }
    }
  }
'''

LOGIN_MUTATION = '''
  mutation Login($email: String!, $password: String!) {
    tokenCreate(email: $email, password: $password) {
      token
      errors { field message }
    }
  }
'''


class TestSaleorGraphQLAPI:

    def test_products_query_returns_200(self):
        """Oracle: HTTP 200 must be returned for a syntactically valid GraphQL query."""
        resp = gql(PRODUCTS_QUERY, {'channel': CHANNEL})
        assert resp.status_code == 200

    def test_products_have_data(self):
        """Oracle (schema validation): response.data.products.edges must be non-empty."""
        resp = gql(PRODUCTS_QUERY, {'channel': CHANNEL})
        data = resp.json()
        assert 'data' in data
        assert len(data['data']['products']['edges']) > 0

    def test_search_by_keyword(self):
        """Oracle: search query must return HTTP 200 with a 'data' key present."""
        resp = gql(SEARCH_QUERY, {'channel': CHANNEL, 'q': 'shirt'})
        assert resp.status_code == 200
        data = resp.json()
        assert 'data' in data

    def test_invalid_channel_returns_error(self):
        """Oracle: an invalid channel slug must produce a GraphQL error or null data."""
        resp = gql(PRODUCTS_QUERY, {'channel': 'invalid-channel-xyz'})
        data = resp.json()
        has_error = 'errors' in data or (
            'data' in data and data['data']['products'] is None)
        assert has_error

    def test_valid_login_returns_token(self):
        """Oracle: valid credentials must return a non-null JWT token and no errors."""
        resp = gql(LOGIN_MUTATION,
                   {'email': 'admin@example.com', 'password': 'admin'})
        data = resp.json()
        assert data['data']['tokenCreate']['errors'] == []
        assert data['data']['tokenCreate']['token'] is not None

    def test_wrong_password_returns_error(self):
        """Oracle: wrong credentials must return a non-empty errors list and no token."""
        resp = gql(LOGIN_MUTATION,
                   {'email': 'admin@example.com', 'password': 'wrongpass'})
        data = resp.json()
        assert len(data['data']['tokenCreate']['errors']) > 0
        assert data['data']['tokenCreate']['token'] is None

    def test_malformed_query_returns_error(self):
        """Oracle: malformed GraphQL syntax must produce an 'errors' key in the response."""
        resp = gql('{ thisIsNotValid }')
        assert resp.status_code in (200, 400)
        data = resp.json()
        assert 'errors' in data
