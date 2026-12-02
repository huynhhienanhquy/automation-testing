from playwright.sync_api import Locator


def by_test_id(name: str) -> property:
    """Declare a class-level locator that resolves against the instance's page."""
    def resolve(owner) -> Locator:
        return owner.page.get_by_test_id(name)

    return property(resolve)
