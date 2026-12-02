import secrets
from dataclasses import dataclass, field
from uuid import uuid4


def unique_email() -> str:
    return f"toolshop-qa-{uuid4().hex}@example.com"


@dataclass(frozen=True)
class Address:
    street: str = "12 Test Lane"
    city: str = "Boston"
    state: str = "MA"
    country: str = "US"
    postal_code: str = "02108"

    def payload(self, legacy: bool) -> dict:
        if legacy:
            return {
                "address": self.street,
                "city": self.city,
                "state": self.state,
                "country": self.country,
                "postcode": self.postal_code,
            }
        return {"address": vars(self)}


@dataclass(frozen=True)
class Customer:
    email: str = field(default_factory=unique_email)
    password: str = field(default_factory=lambda: "Qa9!" + secrets.token_urlsafe(18), repr=False)
    first_name: str = "Taylor"
    last_name: str = "Tester"
    dob: str = "1990-01-01"
    phone: str = "6175550100"
    address: Address = field(default_factory=Address)

    def credentials(self) -> dict:
        return {"email": self.email, "password": self.password}

    def registration(self, legacy: bool) -> dict:
        return {
            **self.credentials(),
            "first_name": self.first_name,
            "last_name": self.last_name,
            "dob": self.dob,
            "phone": self.phone,
            **self.address.payload(legacy),
        }
