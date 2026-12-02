import re
from urllib.parse import parse_qs, urlsplit

from components.locators import by_test_id
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    path = "/checkout"
    continue_signed_in = by_test_id("proceed-2")
    country = by_test_id("country")
    house_number = by_test_id("house_number")
    city = by_test_id("city")
    state = by_test_id("state")
    continue_billing = by_test_id("proceed-3")
    payment_method = by_test_id("payment-method")
    finish = by_test_id("finish")

    @property
    def street(self):
        return self.page.get_by_test_id("address" if self.settings.legacy_routes else "street")

    @property
    def postal_code(self):
        return self.page.get_by_test_id("postcode" if self.settings.legacy_routes else "postal_code")

    @property
    def check_payment(self):
        return self.finish.and_(self.page.get_by_role("button", name="Check payment"))

    @property
    def confirm(self):
        return self.finish.and_(self.page.get_by_role("button", name="Confirm", exact=True))

    @property
    def receipt(self):
        return self.page.get_by_text(re.compile(r"invoice number|order confirmation", re.I))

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
