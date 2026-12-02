from pages.base_page import BasePage


class CartLine:
    def __init__(self, row):
        self.title = row.get_by_test_id("product-title")
        self.quantity = row.get_by_test_id("product-quantity")
        self.price = row.get_by_test_id("product-price")
        self.line_price = row.get_by_test_id("line-price")
        self.remove = row.get_by_test_id("product-remove").or_(row.locator(".btn-danger"))

    def update_quantity(self, quantity: int):
        self.quantity.fill(str(quantity))
        self.quantity.press("Tab")


class CartPage(BasePage):
    path = "/checkout"

    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.rows = page.get_by_role("row")
        self.titles = page.get_by_test_id("product-title")
        self.total = page.get_by_test_id("cart-total")
        self.proceed = page.get_by_test_id("proceed-1")
        self.empty = page.get_by_text("The cart is empty.", exact=False)

    def line(self, name: str) -> CartLine:
        title = self.titles.filter(has_text=name).and_(self.page.get_by_text(name, exact=True))
        return CartLine(self.rows.filter(has=title))
