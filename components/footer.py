from playwright.sync_api import Page


class Footer:
    def __init__(self, page: Page):
        self.github = page.get_by_test_id("footer-learn-github")
