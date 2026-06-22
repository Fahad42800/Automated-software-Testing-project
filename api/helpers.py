"""
helpers.py
GraphQL request helpers for testing the Saleor Commerce API.
"""

import requests

GRAPHQL_URL = 'https://storefront.saleor.io/graphql/'
CHANNEL = 'default-channel'


def gql(query, variables=None, token=None):
    """Send a GraphQL request to the Saleor API and return the raw response."""
    headers = {'Content-Type': 'application/json'}
    if token:
        headers['Authorization'] = f'Bearer {token}'
    resp = requests.post(
        GRAPHQL_URL,
        json={'query': query, 'variables': variables or {}},
        headers=headers,
        timeout=15
    )
    return resp
