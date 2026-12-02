from components.locators import by_test_id
from pages.base_page import BasePage


class CartLine:
    def __init__(self, row):
        self.row = row

    @property
    def title(self):
        return self.row.get_by_test_id("product-title")

    @property
    def quantity(self):
        return self.row.get_by_test_id("product-quantity")

    @property
    def price(self):
        return self.row.get_by_test_id("product-price")

    @property
    def line_price(self):
        return self.row.get_by_test_id("line-price")

    @property
    def remove(self):
        return self.row.get_by_test_id("product-remove").or_(self.row.locator(".btn-danger"))

    def update_quantity(self, quantity: int):
        self.quantity.fill(str(quantity))
        self.quantity.press("Tab")


class CartPage(BasePage):
    path = "/checkout"
    titles = by_test_id("product-title")
    total = by_test_id("cart-total")
    proceed = by_test_id("proceed-1")

    @property
    def rows(self):
        return self.page.get_by_role("row")

    @property
    def empty(self):
        return self.page.get_by_text("The cart is empty.", exact=False)

    def line(self, name: str) -> CartLine:
        title = self.titles.filter(has_text=name).and_(self.page.get_by_text(name, exact=True))
        return CartLine(self.rows.filter(has=title))
