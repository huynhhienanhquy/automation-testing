import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage
from utils.user_factory import Customer

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_contact_missing_message_and_subject_shows_validation(page, settings):
    """Submit the empty Contact form and verify subject and message validation."""
    contact = ContactPage(page, settings)
    contact.open()
    contact.submit.click()
    expect(contact.subject_error).to_contain_text("Subject is required")
    expect(contact.message_error).to_contain_text("Message is required")


def test_contact_topic_options_offer_supported_help_subjects(page, settings):
    """Open Contact and verify selectable topics correspond to actual support categories."""
    contact = ContactPage(page, settings)
    contact.open()
    expect(contact.subject.locator("option:not([disabled])")).to_have_text(
        ["Customer service", "Webmaster", "Return", "Payments", "Warranty", "Status of my order"]
    )


def test_contact_zero_byte_attachment_is_uploaded_and_acknowledged(page, settings, tmp_path):
    """Submit a valid message with a generated empty file and verify upload and acknowledgement."""
    attachment = tmp_path / "empty.txt"
    attachment.touch()
    contact = ContactPage(page, settings)
    contact.open()
    with page.expect_response(
        lambda response: response.url.startswith(f"{settings.api_url}/messages/")
        and response.url.endswith("/attach-file")
        and response.request.method == "POST"
    ) as upload:
        contact.send(Customer(), attachment)
    assert upload.value.ok, f"Attachment upload returned HTTP {upload.value.status}"
    expect(contact.confirmation).to_be_visible()
