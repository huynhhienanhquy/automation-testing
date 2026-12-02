from playwright.sync_api import APIRequestContext, APIResponse

from config.settings import Settings
from utils.user_factory import Customer


class ToolshopAPI:
    def __init__(self, client: APIRequestContext, settings: Settings):
        self.client = client
        self.settings = settings

    def status(self) -> APIResponse:
        return self.client.get("/status")

    def products(self, **filters) -> APIResponse:
        return self.client.get("/products", params=filters)

    def search(self, query: str) -> APIResponse:
        return self.client.get("/products/search", params={"q": query})

    def product(self, product_id: str | int) -> APIResponse:
        return self.client.get(f"/products/{product_id}")

    def register(self, customer: Customer) -> APIResponse:
        return self.client.post("/users/register", data=customer.registration(self.settings.legacy_routes))

    def login(self, customer: Customer) -> APIResponse:
        return self.client.post("/users/login", data=customer.credentials())

    def me(self, token: str | None = None) -> APIResponse:
        headers = {"Authorization": f"Bearer {token}"} if token else None
        return self.client.get("/users/me", headers=headers)
