from decimal import Decimal

from order_service.tax import tax_amount, tax_rate


def test_each_country_has_its_own_rate() -> None:
    assert tax_rate("DE") == Decimal("0.19")
    assert tax_rate("GB") == Decimal("0.20")


def test_country_code_ignores_case() -> None:
    assert tax_rate("fr") == tax_rate("FR")


def test_other_countries_pay_no_tax() -> None:
    assert tax_amount(Decimal("50.00"), "US") == 0
