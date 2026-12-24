import pytest

from order_service.stock import OutOfStockError, Stock


def test_reserved_items_are_no_longer_available() -> None:
    stock = Stock({"MUG": 5})
    stock.reserve({"MUG": 3})
    assert stock.available("MUG") == 2


def test_the_last_item_can_be_reserved() -> None:
    stock = Stock({"MUG": 1})
    stock.reserve({"MUG": 1})
    assert stock.available("MUG") == 0


def test_nothing_is_reserved_when_one_item_is_short() -> None:
    stock = Stock({"MUG": 5, "PEN": 1})
    with pytest.raises(OutOfStockError, match="PEN: wanted 2, have 1"):
        stock.reserve({"MUG": 1, "PEN": 2})
    assert stock.available("MUG") == 5


def test_released_items_can_be_sold_again() -> None:
    stock = Stock({"MUG": 5})
    stock.reserve({"MUG": 5})
    stock.release({"MUG": 2})
    assert stock.available("MUG") == 2
