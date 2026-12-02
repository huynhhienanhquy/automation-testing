import json
import os
from collections.abc import Iterator
from dataclasses import dataclass
from pathlib import Path

import pytest
from playwright.sync_api import APIRequestContext, BrowserContext, Playwright, expect

from api.toolshop_api import ToolshopAPI
from config.settings import Settings
from pages.authentication import LoginPage
from utils.user_factory import Customer


@pytest.fixture(scope="session", autouse=True)
def browser_selectors(playwright: Playwright):
    playwright.selectors.set_test_id_attribute("data-test")
    expect.set_options(timeout=8_000)


@pytest.fixture
def page(page):
    page.set_default_timeout(12_000)
    page.set_default_navigation_timeout(20_000)
    return page


@pytest.fixture(scope="session")
def settings() -> Settings:
    try:
        return Settings.from_environment()
    except ValueError as error:
        pytest.fail(str(error), pytrace=False)


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args, browser_name):
    executable_path = os.getenv("PLAYWRIGHT_EXECUTABLE_PATH")
    if browser_name == "chromium" and executable_path:
        return {**browser_type_launch_args, "executable_path": executable_path}
    return browser_type_launch_args


@pytest.fixture(scope="session")
def api_context(playwright, settings) -> Iterator[APIRequestContext]:
    context = playwright.request.new_context(
        base_url=settings.api_url,
        timeout=15_000,
        extra_http_headers={"Accept": "application/json"},
    )
    try:
        yield context
    finally:
        context.dispose()


@pytest.fixture(scope="session")
def api(api_context, settings):
    return ToolshopAPI(api_context, settings)


def register_customer(api: ToolshopAPI) -> Customer:
    customer = Customer()
    response = api.register(customer)
    if response.status != 201:
        pytest.fail(f"Test account registration returned HTTP {response.status}", pytrace=False)
    return customer


@pytest.fixture
def customer(api):
    return register_customer(api)


@dataclass(frozen=True)
class AuthState:
    customer: Customer
    path: Path
    session_storage: dict[str, str]


@pytest.fixture(scope="session")
def auth_state(browser, api, settings, tmp_path_factory):
    customer = register_customer(api)
    path = tmp_path_factory.mktemp("auth") / "storage_state.json"
    context = browser.new_context()
    try:
        page = context.new_page()
        login = LoginPage(page, settings)
        login.open()
        login.sign_in(customer)
        expect(page).to_have_url(settings.url("/account"))
        page.wait_for_function("() => localStorage.getItem('auth-token') || sessionStorage.getItem('auth-token')")
        storage = page.evaluate("""() => {
            const token = sessionStorage.getItem('auth-token');
            return token ? {'auth-token': token} : {};
        }""")
        context.storage_state(path=path)
    finally:
        context.close()
    try:
        yield AuthState(customer, path, storage)
    finally:
        path.unlink(missing_ok=True)


@pytest.fixture
def authenticated_page(new_context, auth_state, settings):
    context: BrowserContext = new_context(storage_state=auth_state.path)
    if auth_state.session_storage:
        state = json.dumps({"origin": settings.base_url, "values": auth_state.session_storage})
        context.add_init_script(
            f"""(() => {{
                const state = {state};
                if (location.origin === state.origin) {{
                    for (const [key, value] of Object.entries(state.values))
                        sessionStorage.setItem(key, value);
                }}
            }})();"""
        )
    page = context.new_page()
    page.set_default_timeout(12_000)
    page.set_default_navigation_timeout(20_000)
    return page


@pytest.fixture
def customer_page(page, customer, settings):
    login = LoginPage(page, settings)
    login.open()
    login.sign_in(customer)
    expect(page).to_have_url(settings.url("/account"))
    return page


@pytest.hookimpl(wrapper=True)
def pytest_runtest_makereport(item, call):
    report = yield
    if os.getenv("GITHUB_ACTIONS") == "true" and item.get_closest_marker("private_artifacts"):
        if report.failed:
            report.longrepr = "Browser test with a private session failed. Run its node ID locally."
        report.sections.clear()
    return report
