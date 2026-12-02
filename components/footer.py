from playwright.sync_api import Page


class Footer:
    def __init__(self, page: Page):
        self.page = page

    @property
    def github(self):
        return self.page.get_by_test_id("footer-learn-github").or_(
            self.page.get_by_role("link", name="GitHub repo", exact=True)
        ).first
