from api.toolshop_api import ToolshopAPI
from pages.home_page import HomePage


def select_available_product(home: HomePage, api: ToolshopAPI, index: int = 0):
    """Select the indexed live product after checking sale availability on its detail endpoint."""
    home.cards.nth(0).wait_for()
    eligible = 0
    for product_id in home.product_ids():
        response = api.product(product_id)
        if response.status == 404:
            continue
        if not response.ok:
            raise RuntimeError(f"Product availability check returned HTTP {response.status}")
        details = response.json()
        in_stock = details["in_stock"] if "in_stock" in details else details["stock"] > 0
        if in_stock and not details.get("is_rental"):
            if eligible == index:
                return home.select_product(product_id)
            eligible += 1
    raise RuntimeError(f"Catalog must have at least {index + 1} products available to buy")
