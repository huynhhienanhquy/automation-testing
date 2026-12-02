import pytest
from playwright.sync_api import expect

from components.header import Header
from fixtures.catalog import select_available_product
from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.product_page import ProductPage

pytestmark = [pytest.mark.ui, pytest.mark.regression, pytest.mark.private_artifacts]


def add_product(page, settings, api, index=0, quantity=1):
    home = HomePage(page, settings)
    home.open_catalog()
    name, price = select_available_product(home, api, index)
    product = ProductPage(page, settings)
    badge = Header(page).cart_quantity
    before = badge.inner_text() if index else ""
    product.add_to_cart(quantity)
    expect(badge).to_be_visible()
    expect(badge).not_to_have_text(before)
    return name, price


@pytest.mark.smoke
def test_cart_added_product_displays_correct_line_and_total(customer_page, settings, api):
    """An isolated customer adds one in-stock product and sees its unit price and totals."""
    name, price = add_product(customer_page, settings, api)
    Header(customer_page).cart.click()
    cart = CartPage(customer_page, settings)
    line = cart.line(name)
    expect(line.title).to_have_text(name)
    expect(line.quantity).to_have_value("1")
    expect(line.price).to_have_text(f"${price:.2f}")
    expect(line.line_price).to_have_text(f"${price:.2f}")
    expect(cart.total).to_have_text(f"${price:.2f}")


def test_cart_multiple_products_total_matches_quantities(customer_page, settings, api):
    """Add two different items and verify both quantities and the combined money total."""
    first, first_price = add_product(customer_page, settings, api, quantity=2)
    second, second_price = add_product(customer_page, settings, api, index=1)
    assert first != second
    Header(customer_page).cart.click()
    cart = CartPage(customer_page, settings)
    expect(cart.titles).to_have_count(2)
    expect(cart.line(first).quantity).to_have_value("2")
    expect(cart.line(second).quantity).to_have_value("1")
    expect(cart.total).to_have_text(f"${first_price * 2 + second_price:.2f}")


def test_cart_changed_quantity_recalculates_line_and_cart_total(customer_page, settings, api):
    """For a cart with one item, change quantity and verify the saved price calculations."""
    name, price = add_product(customer_page, settings, api)
    Header(customer_page).cart.click()
    cart = CartPage(customer_page, settings)
    line = cart.line(name)
    line.update_quantity(3)
    expect(line.line_price).to_have_text(f"${price * 3:.2f}")
    expect(cart.total).to_have_text(f"${price * 3:.2f}")


def test_cart_remove_only_product_shows_empty_cart(customer_page, settings, api):
    """Remove the sole line from an isolated cart and verify the empty message."""
    name, _ = add_product(customer_page, settings, api)
    Header(customer_page).cart.click()
    cart = CartPage(customer_page, settings)
    cart.line(name).remove.click()
    expect(cart.titles).to_have_count(0)
    expect(cart.empty).to_be_visible()
