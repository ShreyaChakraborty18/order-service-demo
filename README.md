# Order service

> This is a demo repository. It exists to try out BuildSleuth, a tool that explains failed
> GitHub Actions checks. The shop is made up, and nothing here is used in production.

A small Python package that takes orders and works out invoices.

| Module | What it does |
|---|---|
| `money.py` | Rounds amounts and takes shares of them |
| `discounts.py` | Coupon and volume discounts |
| `tax.py` | Sales tax by country |
| `stock.py` | Reserves and releases items |
| `orders.py` | Checks an order and reserves its items |
| `invoices.py` | Combines all of it into an invoice |

## Run the tests

Python 3.14 is needed.

```
pip install -r requirements-dev.txt
python -m pytest
```
