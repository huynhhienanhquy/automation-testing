import pytest
from playwright.sync_api import expect

from components.header import Header
from pages.account_page import AccountPage
from pages.authentication import LoginPage, RegisterPage
from utils.user_factory import Customer

pytestmark = [pytest.mark.ui, pytest.mark.regression]


def test_login_empty_fields_shows_required_validation(page, settings):
    """On sign-in, submit empty inputs and verify both required-field messages."""
    login = LoginPage(page, settings)
    login.open()
    login.submit.click()
    expect(login.email_error).to_contain_text("Email is required")
    expect(login.password_error).to_contain_text("Password is required")


def test_login_unique_unknown_email_shows_rejection(page, settings):
    """An unregistered email must be rejected and remain on the login route."""
    login = LoginPage(page, settings)
    login.open()
    login.sign_in(Customer())
    expect(login.rejected).to_be_visible()
    expect(page).to_have_url(settings.url("/auth/login"))


@pytest.mark.smoke
@pytest.mark.private_artifacts
def test_login_registered_customer_shows_customer_menu(customer_page, settings, customer):
    """A newly registered customer signs in and should see their identity in the menu."""
    expect(customer_page).to_have_url(settings.url("/account"))
    expect(Header(customer_page).menu).to_contain_text(customer.first_name)


@pytest.mark.private_artifacts
def test_logout_signed_in_customer_returns_to_guest(customer_page, settings):
    """Sign out an isolated customer and verify the guest sign-in link returns."""
    header = Header(customer_page)
    header.menu.click()
    header.sign_out.click()
    expect(header.sign_in).to_be_visible()


@pytest.mark.private_artifacts
def test_registration_valid_form_redirects_to_login(page, settings):
    """A valid new customer can register through the UI and continue to sign-in."""
    registration = RegisterPage(page, settings)
    registration.open()
    registration.register(Customer())
    expect(page).to_have_url(settings.url("/auth/login"))
    expect(LoginPage(page, settings).submit).to_be_visible()


@pytest.mark.private_artifacts
def test_profile_saved_session_displays_registered_identity(authenticated_page, auth_state, settings):
    """In a new context restored from the saved session, read the registered customer's profile."""
    profile = AccountPage(authenticated_page, settings)
    profile.open()
    expect(profile.email).to_have_value(auth_state.customer.email)
    expect(profile.first_name).to_have_value(auth_state.customer.first_name)
    expect(profile.last_name).to_have_value(auth_state.customer.last_name)


@pytest.mark.private_artifacts
def test_profile_customer_rename_persists_after_reopening(customer_page, customer, settings):
    """For an isolated customer, update the first name and verify it persists."""
    profile = AccountPage(customer_page, settings)
    profile.open()
    expect(profile.email).to_have_value(customer.email)
    response = profile.rename("Morgan")
    assert response.ok, f"Profile update returned HTTP {response.status}"
    profile.open()
    expect(profile.first_name).to_have_value("Morgan")


@pytest.mark.private_artifacts
def test_account_saved_session_opens_account_without_login(authenticated_page, settings, auth_state):
    """Restore the same read-only session in a separate context and verify its account identity."""
    authenticated_page.goto(settings.url("/account"), wait_until="domcontentloaded")
    expect(authenticated_page).to_have_url(settings.url("/account"))
    expect(Header(authenticated_page).menu).to_contain_text(auth_state.customer.first_name)
