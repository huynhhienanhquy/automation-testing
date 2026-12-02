import re
from urllib.parse import urlsplit

from components.price_slider import PriceSlider
from config.settings import Settings
from pages.base_page import BasePage
from utils.money import dollars


class HomePage(BasePage):
    def __init__(self, page, settings: Settings):
        super().__init__(page, settings)
        self.cards = page.locator('a[data-test^="product-"]')
        self.names = self.cards.get_by_test_id("product-name")
        self.prices = self.cards.get_by_test_id("product-price")
        self.sort = page.get_by_test_id("sort")
        self.query = page.get_by_test_id("search-query")
        self.submit = page.get_by_test_id("search-submit")
        self.reset = page.get_by_test_id("search-reset")
        self.empty_results = page.get_by_text(
            re.compile(r"^\s*0 products found for\b", re.I)
        )
        self.slider = PriceSlider(page)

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
