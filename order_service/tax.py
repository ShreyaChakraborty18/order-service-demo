"""Sales tax by country."""

from decimal import Decimal

from order_service.money import share_of

TAX_PERCENTAGES = {
    "DE": 19,
    "FR": 20,
    "GB": 20,
}


def tax_percentage(country: str) -> int:
    """Zero for countries where the shop does not collect tax."""
    return TAX_PERCENTAGES.get(country.upper(), 0)


def tax_amount(net: Decimal, country: str) -> Decimal:
    return share_of(net, tax_percentage(country))
