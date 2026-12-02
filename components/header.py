from playwright.sync_api import Page

from components.locators import by_test_id


class Header:
    home = by_test_id("nav-home")
    sign_in = by_test_id("nav-sign-in")
    cart = by_test_id("nav-cart")
    cart_quantity = by_test_id("cart-quantity")
    sign_out = by_test_id("nav-sign-out")

    def __init__(self, page: Page):
        self.page = page

    @property
    def menu(self):
        return self.page.get_by_test_id("nav-menu").or_(self.page.get_by_test_id("nav-user-menu"))
