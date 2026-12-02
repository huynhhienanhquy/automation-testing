from playwright.sync_api import Page

from config.settings import Settings


class BasePage:
    path = "/"

    def __init__(self, page: Page, settings: Settings):
        self.page = page
        self.settings = settings

    def open(self):
        self.page.goto(self.settings.url(self.path), wait_until="domcontentloaded")
