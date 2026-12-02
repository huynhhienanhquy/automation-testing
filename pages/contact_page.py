from pages.base_page import BasePage


class ContactPage(BasePage):
    path = "/contact"

    def __init__(self, page, settings):
        super().__init__(page, settings)
        self.first_name = page.get_by_test_id("first-name")
        self.last_name = page.get_by_test_id("last-name")
        self.email = page.get_by_test_id("email")
        self.subject = page.get_by_test_id("subject")
        self.message = page.get_by_test_id("message")
        self.attachment = page.get_by_test_id("attachment")
        self.submit = page.get_by_test_id("contact-submit")
        self.subject_error = page.get_by_test_id("subject-error")
        self.message_error = page.get_by_test_id("message-error")
        self.confirmation = page.get_by_text("Thanks for your message", exact=False)

    def send(self, customer, file_path):
        self.first_name.fill(customer.first_name)
        self.last_name.fill(customer.last_name)
        self.email.fill(customer.email)
        self.subject.select_option("customer-service")
        self.message.fill("Toolshop practice exercise: checking the contact form with an empty file.")
        self.attachment.set_input_files(file_path)
        self.submit.click()
