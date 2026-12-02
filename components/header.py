from playwright.sync_api import Page


class Header:
    def __init__(self, page: Page):
        self.home = page.get_by_test_id("nav-home")
        self.sign_in = page.get_by_test_id("nav-sign-in")
        self.cart = page.get_by_test_id("nav-cart")
        self.cart_quantity = page.get_by_test_id("cart-quantity")
        self.menu = page.get_by_test_id("nav-menu").or_(page.get_by_test_id("nav-user-menu"))
        self.sign_out = page.get_by_test_id("nav-sign-out")
