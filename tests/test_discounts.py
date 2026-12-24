from decimal import Decimal

import pytest

from order_service.discounts import coupon_rate, discount_amount, volume_rate


def test_coupon_code_ignores_case() -> None:
    assert coupon_rate("spring15") == coupon_rate("SPRING15") == Decimal("0.15")


def test_unknown_coupon_is_refused() -> None:
    with pytest.raises(ValueError, match="unknown coupon: FREE"):
        coupon_rate("FREE")


@pytest.mark.parametrize(
    ("quantity", "rate"), [(19, "0"), (20, "0.05"), (49, "0.05"), (50, "0.10")]
)
def test_volume_discount_starts_at_its_minimum(quantity: int, rate: str) -> None:
    assert volume_rate(quantity) == Decimal(rate)


def test_small_order_without_coupon_has_no_discount() -> None:
    assert discount_amount(Decimal("40.00"), 2, None) == 0
