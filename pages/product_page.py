from pages.base_page import BasePage


class ProductPage(BasePage):
    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.name = page.get_by_role("heading", level=1).and_(page.get_by_test_id("product-name"))
        self.price = page.get_by_test_id("unit-price")
        self.description = page.get_by_test_id("product-description")
        self.quantity = page.get_by_test_id("quantity")
        self.increase = page.get_by_test_id("increase-quantity")
        self.decrease = page.get_by_test_id("decrease-quantity")
        self.add_button = page.get_by_test_id("add-to-cart")

    def add_to_cart(self, quantity: int = 1):
        for _ in range(quantity - 1):
            self.increase.click()
        self.add_button.click()
