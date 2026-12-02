from urllib.parse import urlsplit

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression, pytest.mark.mocking]


def test_catalog_blocking_images_keeps_search_usable(page, settings):
    """Abort image requests, then verify actual aborts and usable catalog search."""
    blocked = []

    def block_images(route):
        if route.request.resource_type == "image":
            blocked.append(route.request.url)
            route.abort("blockedbyclient")
        else:
            route.continue_()

    page.route("**/*", block_images)
    home = HomePage(page, settings)
    with page.expect_event("requestfailed", lambda request: request.resource_type == "image") as failed:
        home.open_catalog()
        image = home.cards.locator("img").nth(0)
        expect(image).to_be_visible()
    home.search("pliers")
    expect(home.names.nth(0)).to_contain_text("Pliers")
    assert blocked and failed.value.url in blocked
    assert image.evaluate("(image) => image.naturalWidth") == 0


def test_catalog_empty_response_displays_empty_state(page, settings):
    """From a populated catalog, mock search and verify that stale cards are cleared."""
    intercepted = []

    def respond(route):
        if route.request.method == "OPTIONS":
            route.continue_()
            return
        intercepted.append(route.request.method)
        route.fulfill(
            status=200,
            headers={"access-control-allow-origin": settings.base_url},
            json={"data": [], "current_page": 1, "last_page": 1, "per_page": 9, "total": 0,
                  "from": None, "to": None},
        )

    def products(url):
        return url.startswith(f"{settings.api_url}/") and urlsplit(url).path == "/products/search"

    page.route(products, respond)
    home = HomePage(page, settings)
    home.open_catalog()
    expect(home.cards.nth(0)).to_be_visible()
    home.search("pliers")
    expect(home.empty_results).to_be_visible()
    expect(home.cards).to_have_count(0)
    assert intercepted
