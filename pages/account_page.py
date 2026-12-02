from pages.base_page import BasePage


class AccountPage(BasePage):
    path = "/account/profile"

    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.first_name = page.get_by_test_id("first-name")
        self.last_name = page.get_by_test_id("last-name")
        self.email = page.get_by_test_id("email")
        self.save = page.get_by_test_id("update-profile-submit")

    def rename(self, first_name):
        self.first_name.fill(first_name)
        with self.page.expect_response(
            lambda response: response.url.startswith(f"{self.settings.api_url}/users/")
            and response.request.method in {"PUT", "PATCH"}
        ) as result:
            self.save.click()
        return result.value
