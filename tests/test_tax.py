from decimal import Decimal

from order_service.tax import tax_amount, tax_percentage


def test_each_country_has_its_own_percentage() -> None:
    assert tax_percentage("DE") == 19
    assert tax_percentage("GB") == 20


def test_country_code_ignores_case() -> None:
    assert tax_percentage("fr") == tax_percentage("FR")


def test_other_countries_pay_no_tax() -> None:
    assert tax_amount(Decimal("50.00"), "US") == 0
