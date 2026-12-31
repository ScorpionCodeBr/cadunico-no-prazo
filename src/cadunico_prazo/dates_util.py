"""Month arithmetic helpers (stdlib only).

All CadÚnico cohort rules are expressed in months and years, so the core
operation is adding months to a (year, month) pair or to a full date,
clamping the day to the last day of the target month (e.g. 31 Jan + 1
month -> 28 or 29 Feb, depending on leap years).
"""

from __future__ import annotations

import calendar
from datetime import date


def add_months(year: int, month: int, months: int) -> tuple[int, int]:
    """Add ``months`` to a (year, month) pair. Returns (year, month)."""
    if not 1 <= month <= 12:
        raise ValueError("month must be between 1 and 12")
    total = (year * 12 + (month - 1)) + months
    new_year, new_month0 = divmod(total, 12)
    return new_year, new_month0 + 1


def add_months_to_date(d: date, months: int) -> date:
    """Add ``months`` to a date, clamping the day to the target month."""
    y, m = add_months(d.year, d.month, months)
    last_day = calendar.monthrange(y, m)[1]
    return date(y, m, min(d.day, last_day))


def months_between(y1: int, m1: int, y2: int, m2: int) -> int:
    """Whole months from (y1, m1) to (y2, m2); negative if backwards."""
    return (y2 - y1) * 12 + (m2 - m1)
