"""Money as integer cents, so totals never drift by a fraction of a cent."""
from __future__ import annotations


def to_cents(amount: str | int | float) -> int:
    """Parse ``"12.50"``, ``12.5`` or ``12`` into cents (1250).

    Strings may carry a leading currency symbol and thousands separators,
    e.g. ``"$1,299.99"``. More than two decimal places is an error.
    """
    if isinstance(amount, int):
        return amount * 100
    if isinstance(amount, float):
        return int(round(amount * 100))
    text = amount.strip().lstrip("$").replace(",", "")
    if not text:
        raise ValueError("empty amount")
    negative = text.startswith("-")
    if negative:
        text = text[1:]
    whole, _, frac = text.partition(".")
    if len(frac) > 2:
        raise ValueError(f"too many decimal places in {amount!r}")
    if not whole.isdigit() or (frac and not frac.isdigit()):
        raise ValueError(f"not an amount: {amount!r}")
    cents = int(whole) * 100 + int(frac.ljust(2, "0") or 0)
    return -cents if negative else cents


def format_cents(cents: int) -> str:
    """Render cents as ``"$1,299.99"``; negative amounts as ``"-$5.00"``."""
    sign = "-" if cents < 0 else ""
    cents = abs(cents)
    dollars, rest = divmod(cents, 100)
    return f"{sign}${dollars:,}.{rest:02d}"


def percent_of(cents: int, percent: float) -> int:
    """``percent`` % of ``cents``, rounded half up to a whole cent."""
    exact = cents * percent / 100
    return int(exact + 0.5) if exact >= 0 else -int(-exact + 0.5)


def split_evenly(cents: int, parts: int) -> list[int]:
    """Split ``cents`` into ``parts`` amounts that differ by at most one cent and sum
    exactly to ``cents``. Earlier parts get the extra cents."""
    if parts <= 0:
        raise ValueError("parts must be positive")
    base, extra = divmod(cents, parts)
    return [base + 1 if i < extra else base for i in range(parts)]
