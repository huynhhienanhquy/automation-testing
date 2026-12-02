import json
import re
from pathlib import Path
from urllib.parse import unquote, urlsplit

import pytest
from playwright.sync_api import expect

from components.footer import Footer
from components.header import Header
from fixtures.catalog import select_available_product
from pages.home_page import HomePage
from pages.product_page import ProductPage
from utils.money import dollars

pytestmark = [pytest.mark.ui, pytest.mark.regression]

SEARCH_CASES = json.loads(
    (Path(__file__).resolve().parents[2] / "data" / "search.json").read_text(encoding="utf-8")
)


def visible_results(home, response):
    assert response.ok, f"Catalog returned HTTP {response.status}"
    products = response.json()["data"]
    if products:
        expect(home.names).to_have_text([item["name"] for item in products])
    else:
        expect(home.cards).to_have_count(0)
    return products


@pytest.mark.smoke
def test_catalog_home_displays_product_cards(page, settings):
    """On the storefront, confirm that the catalog renders the products returned by the API."""
    home = HomePage(page, settings)
    products = visible_results(home, home.open_catalog())
    assert products
    assert [dollars(text) for text in home.prices.all_text_contents()] == [
        dollars(str(item["price"])) for item in products
    ]


@pytest.mark.parametrize("case", SEARCH_CASES, ids=[case["id"] for case in SEARCH_CASES])
def test_search_keyword_displays_only_matches_or_empty_state(page, settings, case):
    """From a populated catalog, submit a keyword and verify the names or empty message."""
    home = HomePage(page, settings)
    home.open_catalog()
    products = visible_results(home, home.search(case["query"]))
    if case["has_matches"]:
        assert products, f"No product matched {case['query']!r}"
        assert all(case["query"].casefold() in item["name"].casefold() for item in products)
    else:
        assert not products, f"Unexpected matches for {case['query']!r}"
        expect(home.empty_results).to_be_visible()


def test_search_reset_restores_initial_catalog(page, settings):
    """With a search active, reset the input and restore the original visible product names."""
    home = HomePage(page, settings)
    initial = visible_results(home, home.open_catalog())
    assert initial
    visible_results(home, home.search("pliers"))
    home.clear_search()
    expect(home.query).to_have_value("")
    expect(home.names).to_have_text([item["name"] for item in initial])


@pytest.mark.parametrize(
    ("label", "field", "descending"),
    [
        ("Name (A - Z)", "name", False),
        ("Name (Z - A)", "name", True),
        ("Price (Low - High)", "price", False),
        ("Price (High - Low)", "price", True),
    ],
    ids=["name-asc", "name-desc", "price-asc", "price-desc"],
)
def test_sort_selected_direction_orders_visible_results(page, settings, label, field, descending):
    """From the catalog, select a sort label and verify the order of every visible result."""
    home = HomePage(page, settings)
    home.open_catalog()
    products = visible_results(home, home.sort_by(label))
    values = (
        [text.strip().casefold() for text in home.names.all_text_contents()]
        if field == "name" else [dollars(text) for text in home.prices.all_text_contents()]
    )
    assert products and len(set(values)) >= 2
    assert values == sorted(values, reverse=descending), f"{label}: displayed {values!r}"


@pytest.mark.parametrize("kind", ["brand", "category"])
def test_filter_selected_group_displays_only_group_members(page, settings, kind):
    """Choose a filter tied to an existing product and verify membership for every result."""
    home = HomePage(page, settings)
    initial = visible_results(home, home.open_catalog())
    assert initial
    group = initial[0][kind]["id"]
    matches = visible_results(home, home.filter_by(kind, group))
    assert matches
    assert all(item[kind]["id"] == group for item in matches)


def test_filter_category_and_brand_returns_their_intersection(page, settings):
    """Select a known category and brand together and verify that both filters are applied."""
    home = HomePage(page, settings)
    initial = visible_results(home, home.open_catalog())
    assert initial
    category = initial[0]["category"]["id"]
    brand = initial[0]["brand"]["id"]
    visible_results(home, home.filter_by("category", category))
    results = visible_results(home, home.filter_by("brand", brand))
    assert results
    assert all(item["category"]["id"] == category and item["brand"]["id"] == brand for item in results)

def test_price_slider_lower_maximum_filters_visible_prices(page, settings):
    """With the catalog visible, move the upper thumb left and verify the new price cap."""
    home = HomePage(page, settings)
    home.open_catalog()
    initial = home.slider.upper_bound()
    response = home.decrease_maximum_price()
    prices = visible_results(home, response)
    upper = home.slider.upper_bound()
    assert prices and 0 < upper < initial
    assert all(dollars(text) <= upper for text in home.prices.all_text_contents())


@pytest.mark.smoke
def test_product_detail_matches_listing_name_price_and_description(page, settings, api):
    """Open an available catalog item and verify its name, price and description."""
    home = HomePage(page, settings)
    home.open_catalog()
    name, price = select_available_product(home, api)
    product = ProductPage(page, settings)
    expect(product.name).to_have_text(name)
    expect(product.price).to_have_text(f"{price:.2f}")
    expect(product.description).to_have_text(re.compile(r"\S{15}"))


def test_product_quantity_increment_and_decrement_display_selected_count(page, settings, api):
    """On an available product, use both quantity controls and verify each selected count."""
    home = HomePage(page, settings)
    home.open_catalog()
    select_available_product(home, api)
    product = ProductPage(page, settings)
    expect(product.quantity).to_have_value("1")
    product.increase.click()
    expect(product.quantity).to_have_value("2")
    product.decrease.click()
    expect(product.quantity).to_have_value("1")


def test_navigation_home_from_contact_opens_catalog(page, settings):
    """From Contact, use Home and verify that the catalog is reachable through navigation."""
    page.goto(settings.url("/contact"), wait_until="domcontentloaded")
    Header(page).home.click()
    expect(page).to_have_url(settings.url())
    expect(HomePage(page, settings).cards.nth(0)).to_be_visible()


def test_footer_github_opens_repository_in_new_tab(page, settings):
    """From the footer, open the GitHub link and verify the new tab targets the repo."""
    page.goto(settings.url("/"), wait_until="domcontentloaded")
    footer = Footer(page)
    href = footer.github.get_attribute("href")
    assert href
    destination = urlsplit(href)
    assert (destination.scheme, destination.netloc, destination.path.rstrip("/")) == (
        "https", "github.com", "/testsmith-io/practice-software-testing",
    )
    page.context.route(href, lambda route: route.fulfill(body="Toolshop repository destination"))
    with page.expect_popup() as popup:
        footer.github.click()
    popup.value.wait_for_url(lambda url: unquote(url).rstrip("/") == href.rstrip("/"),
                             wait_until="commit")
    assert popup.value != page
