"""Amounts of money. Every amount is a Decimal with two places."""

from decimal import ROUND_HALF_UP, Decimal

CENT = Decimal("0.01")


def round_money(amount: Decimal) -> Decimal:
    return amount.quantize(CENT, rounding=ROUND_HALF_UP)


def share_of(amount: Decimal, rate: Decimal) -> Decimal:
    """The part of an amount that a rate stands for: 0.25 is a quarter of it."""
    if not 0 <= rate <= 1:
        raise ValueError(f"rate must be between 0 and 1, got {rate}")
    return round_money(amount * rate)
