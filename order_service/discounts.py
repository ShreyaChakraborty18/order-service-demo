"""Discounts for coupons and for large orders."""

from decimal import Decimal

from order_service.discount_rules import COUPONS, VOLUME_DISCOUNTS
from order_service.money import share_of


def coupon_percent(code: str | None) -> int:
    if code is None:
        return 0
    try:
        return COUPONS[code.upper()]
    except KeyError:
        raise ValueError(f"unknown coupon: {code}") from None


def volume_percent(quantity: int) -> int:
    return next((percent for minimum, percent in VOLUME_DISCOUNTS if quantity >= minimum), 0)


def discount_amount(subtotal: Decimal, quantity: int, coupon: str | None) -> Decimal:
    """The better of the two discounts. They are never combined."""
    percent = max(coupon_percent(coupon), volume_percent(quantity))
    return share_of(subtotal, Decimal(percent) / 100)
