from decimal import Decimal

import pytest

from order_service.money import round_money, share_of


def test_half_a_cent_is_rounded_up() -> None:
    assert round_money(Decimal("2.345")) == Decimal("2.35")


def test_share_is_rounded_to_cents() -> None:
    assert share_of(Decimal("9.99"), Decimal("0.15")) == Decimal("1.50")


def test_share_can_be_nothing_or_everything() -> None:
    assert share_of(Decimal("8.00"), Decimal(0)) == 0
    assert share_of(Decimal("8.00"), Decimal(1)) == Decimal("8.00")


@pytest.mark.parametrize("rate", ["-0.1", "1.5"])
def test_impossible_rate_is_refused(rate: str) -> None:
    with pytest.raises(ValueError, match="between 0 and 1"):
        share_of(Decimal("8.00"), Decimal(rate))
