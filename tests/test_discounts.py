from decimal import Decimal

import pytest

from order_service.discounts import coupon_percent, discount_amount, volume_percent


def test_coupon_code_ignores_case() -> None:
    assert coupon_percent("spring15") == coupon_percent("SPRING15") == 15


def test_unknown_coupon_is_refused() -> None:
    with pytest.raises(ValueError, match="unknown coupon: FREE"):
        coupon_percent("FREE")


@pytest.mark.parametrize(
    ("quantity", "percent"), [(19, 0), (20, 5), (49, 5), (50, 10)]
)
def test_volume_discount_starts_at_its_minimum(quantity: int, percent: int) -> None:
    assert volume_percent(quantity) == percent


def test_small_order_without_coupon_has_no_discount() -> None:
    assert discount_amount(Decimal("40.00"), 2, None) == 0
