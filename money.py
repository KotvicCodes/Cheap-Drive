"""Exact euro amounts for the command-line options."""
import argparse
from decimal import Decimal, InvalidOperation


def euro_cents(value: str) -> int:
    """Parse exact positive euro amounts without silently rounding a bid."""
    try:
        cents = Decimal(value) * 100
        if not cents.is_finite() or cents <= 0 or cents != cents.to_integral_value():
            raise ValueError
        if cents > 2**53 - 1:
            raise ValueError
        return int(cents)
    except (InvalidOperation, ValueError):
        raise argparse.ArgumentTypeError("use a positive euro amount with at most two decimal places") from None
