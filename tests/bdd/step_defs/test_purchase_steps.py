"""Purchase scenarios begin with a fresh registered customer and end with a receipt."""
import re

import pytest
from playwright.sync_api import expect
from pytest_bdd import given, parsers, scenarios, then, when

from components.header import Header
from fixtures.catalog import select_available_product
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.home_page import HomePage
from pages.product_page import ProductPage

pytestmark = [pytest.mark.bdd, pytest.mark.regression, pytest.mark.private_artifacts]

scenarios("../features/purchase.feature")


@given("a signed-in practice customer is viewing the catalog", target_fixture="catalog")
def catalog(customer_page, settings):
    home = HomePage(customer_page, settings)
    home.open_catalog()
    return home


@when(parsers.parse('the customer searches for "{keyword}"'))
def search(catalog, keyword):
    response = catalog.search(keyword)
    results = response.json()["data"]
    assert response.ok and results
    expect(catalog.names).to_have_text([item["name"] for item in results])
    assert all(keyword.casefold() in item["name"].casefold() for item in results)


@when(parsers.parse("adds {quantity:d} of a matching product to the cart"))
def add_product(catalog, quantity, customer_page, settings, api):
    select_available_product(catalog, api)
    product = ProductPage(customer_page, settings)
    product.add_to_cart(quantity)
    expect(Header(customer_page).cart_quantity).to_be_visible()


@when("checks out using cash on delivery")
def checkout(customer_page, customer, settings):
    Header(customer_page).cart.click()
    CartPage(customer_page, settings).proceed.click()
    checkout_page = CheckoutPage(customer_page, settings)
    checkout_page.continue_signed_in.click()
    for field, value in checkout_page.set_billing_address(customer.address):
        expect(field).to_have_value(value)
    checkout_page.continue_billing.click()
    checkout_page.pay_on_delivery()


@then("the store confirms the order with an invoice number")
def receipt(customer_page, settings):
    checkout = CheckoutPage(customer_page, settings)
    expect(checkout.receipt).to_contain_text(re.compile(r"INV[-\w]*\d", re.I), timeout=15_000)
