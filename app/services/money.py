"""Bahraini dinar amounts.

The dinar has 1000 fils, so every amount is kept to 3 decimal places.
Halves round up (0.0005 -> 0.001), which is how an invoice is rounded,
not Python's default round-half-to-even.
"""

from decimal import ROUND_HALF_UP, Decimal

PLACES = Decimal("0.001")
ZERO = Decimal("0.000")

# Money and quantity columns are NUMERIC(12, 3).
MAX_AMOUNT = Decimal("999999999.999")


def money(value: Decimal | int | str) -> Decimal:
    return Decimal(value).quantize(PLACES, rounding=ROUND_HALF_UP)


def line_amount(quantity: Decimal, unit_price: Decimal) -> Decimal:
    """What one line costs, rounded to the fils the customer pays."""
    return money(quantity * unit_price)
