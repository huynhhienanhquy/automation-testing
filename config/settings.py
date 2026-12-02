import os
from dataclasses import dataclass
from urllib.parse import urlsplit

from dotenv import load_dotenv


@dataclass(frozen=True)
class Settings:
    base_url: str
    api_url: str
    route_prefix: str

    @classmethod
    def from_environment(cls) -> "Settings":
        load_dotenv()
        urls = {}
        for name in ("BASE_URL", "API_URL"):
            value = os.getenv(name, "").rstrip("/")
            parts = urlsplit(value)
            if parts.scheme not in {"http", "https"} or not parts.netloc or (
                parts.path or parts.query or parts.fragment or parts.username
            ):
                raise ValueError(f"Set {name} to an HTTP(S) origin in the environment or .env")
            urls[name] = value
        prefix = os.getenv("ROUTE_PREFIX", "")
        if prefix not in {"", "/#"}:
            raise ValueError("ROUTE_PREFIX must be empty or /#")
        return cls(urls["BASE_URL"], urls["API_URL"], prefix)

    @property
    def legacy_routes(self) -> bool:
        return self.route_prefix == "/#"

    def url(self, path: str = "/") -> str:
        return f"{self.base_url}{self.route_prefix}/{path.lstrip('/')}"
