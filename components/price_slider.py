from playwright.sync_api import Page


class PriceSlider:
    def __init__(self, page: Page):
        self.maximum = page.get_by_role("slider", name="ngx-slider-max")

    def decrease_maximum(self):
        self.maximum.press("PageDown")

    def upper_bound(self) -> int:
        return int(self.maximum.get_attribute("aria-valuenow"))
