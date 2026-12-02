from decimal import Decimal


def dollars(text: str) -> Decimal:
    return Decimal(text.strip().removeprefix("$").replace(",", ""))
