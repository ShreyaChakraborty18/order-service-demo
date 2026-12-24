"""Keeps count of the items that can still be sold."""

from collections.abc import Mapping


class OutOfStockError(Exception):
    pass


class Stock:
    def __init__(self, items: Mapping[str, int]) -> None:
        self._items = dict(items)

    def available(self, sku: str) -> int:
        return self._items.get(sku, 0)

    def reserve(self, wanted: Mapping[str, int]) -> None:
        """Take all the items, or none of them when one is short."""
        for sku, quantity in wanted.items():
            if self.available(sku) < quantity:
                raise OutOfStockError(f"{sku}: wanted {quantity}, have {self.available(sku)}")
        for sku, quantity in wanted.items():
            self._items[sku] -= quantity

    def release(self, items: Mapping[str, int]) -> None:
        for sku, quantity in items.items():
            self._items[sku] = self.available(sku) + quantity
