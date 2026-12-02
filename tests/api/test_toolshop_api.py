from decimal import Decimal
from uuid import uuid4

import pytest

from utils.user_factory import Customer

pytestmark = [pytest.mark.api, pytest.mark.regression]


@pytest.mark.smoke
def test_status_get_reports_toolshop_service(api):
    """On a reachable API, GET status must identify Toolshop and its version."""
    response = api.status()
    assert response.status == 200, f"Status endpoint returned HTTP {response.status}"
    status = response.json()
    assert status["app_name"] == "Toolshop"
    assert isinstance(status["version"], str) and status["version"]


def test_products_get_returns_json_pagination_and_typed_items(api):
    """For a populated catalog, GET products returns pagination and typed product data."""
    response = api.products()
    assert response.status == 200
    body = response.json()
    for key in ("current_page", "per_page", "total"):
        assert type(body[key]) is int and body[key] > 0, f"Invalid {key}: {body[key]!r}"
    assert isinstance(body["data"], list) and body["data"]
    for product in body["data"]:
        assert type(product["id"]) in (str, int) and product["id"]
        assert isinstance(product["name"], str) and product["name"].strip()
        assert type(product["price"]) in (int, float) and product["price"] >= 0


def test_product_existing_id_returns_matching_detail(api):
    """Take an ID from the current catalog and compare its detail name, ID and price."""
    listing = api.products()
    assert listing.ok
    candidate = listing.json()["data"][0]
    response = api.product(candidate["id"])
    assert response.status == 200
    product = response.json()
    assert (product["id"], product["name"]) == (candidate["id"], candidate["name"])
    assert Decimal(str(product["price"])) == Decimal(str(candidate["price"]))
    assert product["description"].strip()


def test_product_unknown_id_returns_not_found(api):
    """For a generated missing ID, check the product endpoint's 404 and error body."""
    response = api.product(uuid4().hex)
    assert response.status == 404
    assert "not found" in response.json()["message"].lower()


def test_search_products_query_returns_matching_names(api):
    """For an existing keyword, GET search returns at least one product with that name."""
    response = api.search("pliers")
    assert response.status == 200
    results = response.json()["data"]
    assert results and all("pliers" in item["name"].casefold() for item in results)


def test_registration_new_email_creates_customer_identity(api):
    """Register a unique practice customer and verify the returned identity."""
    customer = Customer()
    response = api.register(customer)
    assert response.status == 201
    created = response.json()
    assert created["id"]
    assert created["email"] == customer.email
    assert created["first_name"] == customer.first_name
    assert created["last_name"] == customer.last_name


def test_login_valid_customer_returns_token_and_reads_self(api, customer):
    """With a fresh customer, exchange credentials for a token and read that customer's profile."""
    response = api.login(customer)
    assert response.status == 200
    token = response.json().get("access_token")
    assert isinstance(token, str) and len(token) > 10
    profile = api.me(token)
    assert profile.status == 200
    assert profile.json()["email"] == customer.email
    assert profile.json()["first_name"] == customer.first_name


def test_login_unknown_email_is_rejected(api):
    """For a unique nonexistent email, POST login rejects the request without issuing a token."""
    response = api.login(Customer())
    assert response.status == 401
    assert "access_token" not in response.json()


def test_profile_without_token_requires_authentication(api):
    """Without credentials, GET the current profile and verify it is unauthorized."""
    response = api.me()
    assert response.status == 401
    assert "email" not in response.json()
