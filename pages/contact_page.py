from components.locators import by_test_id
from pages.base_page import BasePage


class ContactPage(BasePage):
    path = "/contact"
    first_name = by_test_id("first-name")
    last_name = by_test_id("last-name")
    email = by_test_id("email")
    subject = by_test_id("subject")
    message = by_test_id("message")
    attachment = by_test_id("attachment")
    submit = by_test_id("contact-submit")
    subject_error = by_test_id("subject-error")
    message_error = by_test_id("message-error")

    @property
    def confirmation(self):
        return self.page.get_by_text("Thanks for your message", exact=False)

    def send(self, customer, file_path):
        self.first_name.fill(customer.first_name)
        self.last_name.fill(customer.last_name)
        self.email.fill(customer.email)
        self.subject.select_option("customer-service")
        self.message.fill("Toolshop practice exercise: checking the contact form with an empty file.")
        self.attachment.set_input_files(file_path)
        self.submit.click()
