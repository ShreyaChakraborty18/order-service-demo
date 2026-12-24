from decimal import Decimal

from order_service.invoices import create_invoice, format_invoice
from order_service.orders import Order, OrderLine


def order_of(quantity: int, country: str = "US", coupon: str | None = None) -> Order:
    return Order((OrderLine("MUG", quantity, Decimal("8.50")),), country, coupon)


def test_invoice_without_discount_or_tax_is_the_subtotal() -> None:
    assert create_invoice("2026-001", order_of(2)).total == Decimal("17.00")


def test_invoice_uses_the_better_discount() -> None:
    invoice = create_invoice("2026-002", order_of(20, coupon="WELCOME10"))
    assert invoice.discount == Decimal("17.00")
    assert invoice.total == Decimal("153.00")


def test_invoice_adds_the_tax_of_the_country() -> None:
    invoice = create_invoice("2026-003", order_of(2, country="GB"))
    assert invoice.tax == Decimal("3.40")
    assert invoice.total == Decimal("20.40")


def test_printed_invoice_shows_items_and_total() -> None:
    text = format_invoice(create_invoice("2026-004", order_of(3)))
    assert text.startswith("Invoice 2026-004\n")
    assert "3 x MUG: 25.50" in text
    assert text.endswith("Total: 25.50")
