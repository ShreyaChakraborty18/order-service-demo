from decimal import Decimal

import pytest

from order_service.orders import OrderLine, place_order
from order_service.stock import OutOfStockError, Stock

MUG = OrderLine("MUG", 2, Decimal("8.50"))
PEN = OrderLine("PEN", 3, Decimal("1.20"))


def test_subtotal_adds_up_all_lines() -> None:
    order = place_order(Stock({"MUG": 9, "PEN": 9}), [MUG, PEN], "GB")
    assert order.quantity == 5
    assert order.subtotal == Decimal("20.60")


def test_placing_an_order_reserves_its_items() -> None:
    stock = Stock({"MUG": 9})
    place_order(stock, [MUG], "GB")
    assert stock.available("MUG") == 7


def test_lines_with_the_same_item_share_its_stock() -> None:
    with pytest.raises(OutOfStockError, match="wanted 4, have 3"):
        place_order(Stock({"MUG": 3}), [MUG, MUG], "GB")


def test_empty_order_is_refused() -> None:
    with pytest.raises(ValueError, match="at least one line"):
        place_order(Stock({}), [], "GB")


def test_unknown_coupon_leaves_the_stock_alone() -> None:
    stock = Stock({"MUG": 9})
    with pytest.raises(ValueError, match="unknown coupon"):
        place_order(stock, [MUG], "GB", coupon="FREE")
    assert stock.available("MUG") == 9
