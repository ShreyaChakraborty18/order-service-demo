"""Works out what a customer pays, and prints it."""

from dataclasses import dataclass
from decimal import Decimal

from order_service.discounts import discount_amount
from order_service.orders import Order
from order_service.tax import tax_amount, tax_percentage


@dataclass(frozen=True)
class Invoice:
    number: str
    order: Order
    discount: Decimal
    tax: Decimal

    @property
    def net(self) -> Decimal:
        return self.order.subtotal - self.discount

    @property
    def total(self) -> Decimal:
        return self.net + self.tax


def create_invoice(number: str, order: Order) -> Invoice:
    """Tax is charged on what is left after the discount."""
    discount = discount_amount(order.subtotal, order.quantity, order.coupon)
    tax = tax_amount(order.subtotal - discount, order.country)
    return Invoice(number, order, discount, tax)


def format_invoice(invoice: Invoice) -> str:
    rows = [f"Invoice {invoice.number}", ""]
    for line in invoice.order.lines:
        rows.append(f"{line.quantity} x {line.sku}: {line.total:.2f}")
    rows += [
        "",
        f"Subtotal: {invoice.order.subtotal:.2f}",
        f"Discount: -{invoice.discount:.2f}",
        f"Tax ({tax_percentage(invoice.order.country)}%): {invoice.tax:.2f}",
        f"Total: {invoice.total:.2f}",
    ]
    return "\n".join(rows)
