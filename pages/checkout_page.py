import re
from urllib.parse import parse_qs, urlsplit

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    path = "/checkout"

    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.continue_signed_in = page.get_by_test_id("proceed-2")
        self.street = page.get_by_test_id("address" if settings.legacy_routes else "street")
        self.postal_code = page.get_by_test_id("postcode" if settings.legacy_routes else "postal_code")
        self.country = page.get_by_test_id("country")
        self.house_number = page.get_by_test_id("house_number")
        self.city = page.get_by_test_id("city")
        self.state = page.get_by_test_id("state")
        self.continue_billing = page.get_by_test_id("proceed-3")
        self.payment_method = page.get_by_test_id("payment-method")
        self.finish = page.get_by_test_id("finish")
        self.check_payment = self.finish.and_(page.get_by_role("button", name="Check payment"))
        self.confirm = self.finish.and_(page.get_by_role("button", name="Confirm", exact=True))
        self.receipt = page.get_by_text(re.compile(r"invoice number|order confirmation", re.I))

    @property
    def payment_validated(self):
        return self.page.get_by_text("Payment was successful", exact=True)

    def set_billing_address(self, address):
        if self.settings.legacy_routes:
            values = vars(address)
            self.country.fill(address.country)
            self.postal_code.fill(address.postal_code)
            self.street.fill(address.street)
            self.city.fill(address.city)
            self.state.fill(address.state)
        else:
            house = address.street.split()[0]

            def matches_lookup(response):
                return (
                    response.url.startswith(f"{self.settings.api_url}/postcode-lookup?")
                    and parse_qs(urlsplit(response.url).query) == {
                        "country": [address.country],
                        "postcode": [address.postal_code],
                        "house_number": [house],
                    }
                )

            with self.page.expect_response(matches_lookup) as lookup:
                self.country.select_option(address.country)
                self.postal_code.fill(address.postal_code)
                self.house_number.fill(house)
            values = lookup.value.json()
        return [
            (self.street, values["street"]),
            (self.city, values["city"]),
            (self.state, values["state"]),
        ]

    def pay_on_delivery(self):
        self.payment_method.select_option(label="Cash on Delivery")
        if not self.settings.legacy_routes:
            # The Docker UI labels both payment actions Confirm.
            self.check_payment.or_(self.confirm).click()
            self.payment_validated.wait_for(state="visible")
        self.confirm.click()
