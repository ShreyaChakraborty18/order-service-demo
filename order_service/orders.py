"""Orders and the rules for placing one."""

from collections import Counter
from collections.abc import Sequence
from dataclasses import dataclass
from decimal import Decimal

from order_service.discounts import coupon_percent
from order_service.stock import Stock


@dataclass(frozen=True)
class OrderLine:
    sku: str
    quantity: int
    unit_price: Decimal

    @property
    def total(self) -> Decimal:
        return self.unit_price * self.quantity


@dataclass(frozen=True)
class Order:
    lines: tuple[OrderLine, ...]
    country: str
    coupon: str | None = None

    @property
    def quantity(self) -> int:
        return sum(line.quantity for line in self.lines)

    @property
    def subtotal(self) -> Decimal:
        return sum((line.total for line in self.lines), Decimal(0))


def place_order(
    stock: Stock, lines: Sequence[OrderLine], country: str, coupon: str | None = None
) -> Order:
    """Check the order and reserve its items."""
    if not lines:
        raise ValueError("an order needs at least one line")
    if any(line.quantity < 1 for line in lines):
        raise ValueError("every quantity must be at least 1")
    coupon_percent(coupon)  # Refuses a code that does not exist.

    wanted: Counter[str] = Counter()
    for line in lines:
        wanted[line.sku] += line.quantity
    stock.reserve(wanted)
    return Order(tuple(lines), country, coupon)
