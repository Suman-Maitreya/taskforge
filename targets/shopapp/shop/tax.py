"""Sales tax by region, with tax-exempt categories."""
from __future__ import annotations

from .money import percent_of

RATES = {"CA": 7.25, "NY": 4.0, "TX": 6.25, "OR": 0.0, "WA": 6.5}
EXEMPT = {"CA": {"grocery"}, "NY": {"grocery", "clothing"}, "TX": {"grocery"}}


def rate_for(region: str) -> float:
    """Tax rate in percent for a region code; unknown regions raise ``KeyError``."""
    return RATES[region.upper()]


def is_exempt(region: str, category: str) -> bool:
    return category in EXEMPT.get(region.upper(), set())


def tax_for_lines(region: str, lines: list[tuple[str, int]]) -> int:
    """Tax in cents on ``(category, amount)`` lines. Exempt categories are skipped;
    tax is computed on the taxable total, rounded once."""
    rate = rate_for(region)
    taxable = sum(amount for category, amount in lines if not is_exempt(region, category))
    return percent_of(taxable, rate)
