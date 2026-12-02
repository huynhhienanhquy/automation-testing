from components.locators import by_test_id
from pages.base_page import BasePage


class ProductPage(BasePage):
    price = by_test_id("unit-price")
    description = by_test_id("product-description")
    quantity = by_test_id("quantity")
    increase = by_test_id("increase-quantity")
    decrease = by_test_id("decrease-quantity")
    add_button = by_test_id("add-to-cart")

    @property
    def name(self):
        return self.page.get_by_test_id("product-name").and_(self.page.get_by_role("heading", level=1))

    def add_to_cart(self, quantity: int = 1):
        for _ in range(quantity - 1):
            self.increase.click()
        self.add_button.click()
