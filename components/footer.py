from playwright.sync_api import Page

from components.locators import by_test_id


class Footer:
    github = by_test_id("footer-learn-github")

    def __init__(self, page: Page):
        self.page = page
