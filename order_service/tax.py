"""Sales tax by country."""

from decimal import Decimal

from order_service.money import share_of

TAX_RATES = {
    "DE": Decimal("0.19"),
    "FR": Decimal("0.20"),
    "GB": Decimal("0.20"),
}


def tax_rate(country: str) -> Decimal:
    """Zero for countries where the shop does not collect tax."""
    return TAX_RATES.get(country.upper(), Decimal(0))


def tax_amount(net: Decimal, country: str) -> Decimal:
    return share_of(net, tax_rate(country))
