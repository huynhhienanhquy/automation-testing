import re

from pages.base_page import BasePage


class LoginPage(BasePage):
    path = "/auth/login"

    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.email = page.get_by_test_id("email")
        self.password = page.get_by_test_id("password")
        self.submit = page.get_by_test_id("login-submit")
        self.email_error = page.get_by_test_id("email-error")
        self.password_error = page.get_by_test_id("password-error")
        self.rejected = page.get_by_text(
            re.compile(r"invalid (?:email|credentials)|login failed|unauthorized", re.I)
        )

    def sign_in(self, customer):
        self.email.fill(customer.email)
        self.password.fill(customer.password)
        self.submit.click()


class RegisterPage(BasePage):
    path = "/auth/register"

    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.first_name = page.get_by_test_id("first-name")
        self.last_name = page.get_by_test_id("last-name")
        self.dob = page.get_by_test_id("dob")
        self.phone = page.get_by_test_id("phone")
        self.email = page.get_by_test_id("email")
        self.password = page.get_by_test_id("password")
        self.street = page.get_by_test_id("address" if settings.legacy_routes else "street")
        self.postal_code = page.get_by_test_id("postcode" if settings.legacy_routes else "postal_code")
        self.country = page.get_by_test_id("country")
        self.city = page.get_by_test_id("city")
        self.state = page.get_by_test_id("state")
        self.house_number = page.get_by_test_id("house_number")
        self.submit = page.get_by_test_id("register-submit")

    def register(self, customer):
        address = customer.address
        self.first_name.fill(customer.first_name)
        self.last_name.fill(customer.last_name)
        self.dob.fill(customer.dob)
        self.phone.fill(customer.phone)
        self.email.fill(customer.email)
        self.password.fill(customer.password)
        self.country.select_option(address.country)
        if not self.settings.legacy_routes:
            self.house_number.fill(address.street.split()[0])
        self.postal_code.fill(address.postal_code)
        self.city.fill(address.city)
        self.state.fill(address.state)
        self.street.fill(address.street)
        self.submit.click()
