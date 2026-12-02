import re
from urllib.parse import urlsplit

from components.locators import by_test_id
from components.price_slider import PriceSlider
from config.settings import Settings
from pages.base_page import BasePage
from utils.money import dollars


class HomePage(BasePage):
    sort = by_test_id("sort")
    query = by_test_id("search-query")
    submit = by_test_id("search-submit")
    reset = by_test_id("search-reset")

    def __init__(self, page, settings: Settings):
        super().__init__(page, settings)
        self.slider = PriceSlider(page)

    @property
    def cards(self):
        return self.page.locator('a[data-test^="product-"]')

    @property
    def names(self):
        return self.cards.get_by_test_id("product-name")

    @property
    def prices(self):
        return self.cards.get_by_test_id("product-price")

    @property
    def empty_results(self):
        return self.page.get_by_text(re.compile(r"^\s*0 products found for\b", re.I))

    def is_catalog_response(self, response) -> bool:
        url = urlsplit(response.url)
        return (
            response.url.startswith(f"{self.settings.api_url}/")
            and url.path in {"/products", "/products/search"}
            and response.request.resource_type in {"fetch", "xhr"}
        )

    def open_catalog(self):
        return self._update(self.open)

    def search(self, query: str):
        self.query.fill(query)
        return self._update(self.submit.click)

    def clear_search(self):
        return self._update(self.reset.click)

    def sort_by(self, label: str):
        return self._update(lambda: self.sort.select_option(label=label))

    def filter_by(self, kind: str, value: str | int):
        return self._update(self.page.get_by_test_id(f"{kind}-{value}").check)

    def decrease_maximum_price(self):
        return self._update(self.slider.decrease_maximum)

    def product_ids(self) -> list[str]:
        return self.cards.evaluate_all(
            """cards => cards.map(card => card.dataset.test.slice('product-'.length))"""
        )

    def select_product(self, product_id: str):
        card = self.page.get_by_test_id(f"product-{product_id}")
        name = card.get_by_test_id("product-name").inner_text().strip()
        price = dollars(card.get_by_test_id("product-price").inner_text())
        card.click()
        return name, price

    def _update(self, action):
        with self.page.expect_response(self.is_catalog_response, timeout=20_000) as result:
            action()
        return result.value
