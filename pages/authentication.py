import re

from components.locators import by_test_id
from pages.base_page import BasePage


class LoginPage(BasePage):
    path = "/auth/login"
    email = by_test_id("email")
    password = by_test_id("password")
    submit = by_test_id("login-submit")
    email_error = by_test_id("email-error")
    password_error = by_test_id("password-error")

    @property
    def rejected(self):
        return self.page.get_by_text(
            re.compile(r"invalid (?:email|credentials)|login failed|unauthorized", re.I)
        )

    def sign_in(self, customer):
        self.email.fill(customer.email)
        self.password.fill(customer.password)
        self.submit.click()


class RegisterPage(BasePage):
    path = "/auth/register"
    first_name = by_test_id("first-name")
    last_name = by_test_id("last-name")
    dob = by_test_id("dob")
    phone = by_test_id("phone")
    email = by_test_id("email")
    password = by_test_id("password")
    country = by_test_id("country")
    city = by_test_id("city")
    state = by_test_id("state")
    house_number = by_test_id("house_number")
    submit = by_test_id("register-submit")

    @property
    def street(self):
        return self.page.get_by_test_id("address" if self.settings.legacy_routes else "street")

    @property
    def postal_code(self):
        return self.page.get_by_test_id("postcode" if self.settings.legacy_routes else "postal_code")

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
