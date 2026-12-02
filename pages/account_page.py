from components.locators import by_test_id
from pages.base_page import BasePage


class AccountPage(BasePage):
    path = "/account/profile"
    first_name = by_test_id("first-name")
    last_name = by_test_id("last-name")
    email = by_test_id("email")
    save = by_test_id("update-profile-submit")

    def rename(self, first_name):
        self.first_name.fill(first_name)
        with self.page.expect_response(
            lambda response: response.url.startswith(f"{self.settings.api_url}/users/")
            and response.request.method in {"PUT", "PATCH"}
        ) as result:
            self.save.click()
        return result.value
