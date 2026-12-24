"""Discounts for coupons and for large orders."""

from decimal import Decimal

from order_service.money import share_of

COUPON_RATES = {
    "WELCOME10": Decimal("0.10"),
    "SPRING15": Decimal("0.15"),
}
# The smallest number of items for each rate, largest first.
VOLUME_RATES = (
    (50, Decimal("0.10")),
    (20, Decimal("0.05")),
)


def coupon_rate(code: str | None) -> Decimal:
    if code is None:
        return Decimal(0)
    try:
        return COUPON_RATES[code.upper()]
    except KeyError:
        raise ValueError(f"unknown coupon: {code}") from None


def volume_rate(quantity: int) -> Decimal:
    for minimum, rate in VOLUME_RATES:
        if quantity >= minimum:
            return rate
    return Decimal(0)


def discount_amount(subtotal: Decimal, quantity: int, coupon: str | None) -> Decimal:
    """The better of the two discounts. They are never combined."""
    rate = max(coupon_rate(coupon), volume_rate(quantity))
    return share_of(subtotal, rate)
