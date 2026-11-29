"""Shipping cost from weight, destination zone and speed."""
from __future__ import annotations

ZONES = {"local": 0, "domestic": 1, "international": 2}
BASE = [499, 799, 1999]                 # cents, per zone
PER_500G = [100, 150, 500]              # cents per started 500 g above the first kilo
FREE_SHIPPING_OVER = 5000               # domestic and local orders at or above $50 ship free
EXPRESS_MULTIPLIER = 2


def billable_weight(grams: int) -> int:
    """Weight rounded up to the next 100 g; anything under 100 g counts as 100 g."""
    if grams < 0:
        raise ValueError("weight cannot be negative")
    return max(100, -(-grams // 100) * 100)


def shipping_cost(grams: int, zone: str, subtotal: int, express: bool = False) -> int:
    """Shipping in cents. Base price per zone covers the first kilo; each started
    500 g beyond that adds a surcharge. Local and domestic orders with a subtotal of
    at least ``FREE_SHIPPING_OVER`` ship free unless express. Express doubles the price."""
    z = ZONES[zone]
    if not express and z < 2 and subtotal >= FREE_SHIPPING_OVER:
        return 0
    weight = billable_weight(grams)
    extra = max(0, weight - 1000)
    steps = -(-extra // 500)
    cost = BASE[z] + steps * PER_500G[z]
    if express:
        cost *= EXPRESS_MULTIPLIER
    return cost


def delivery_days(zone: str, express: bool = False) -> tuple[int, int]:
    """(earliest, latest) business days to deliver."""
    days = {"local": (1, 2), "domestic": (3, 5), "international": (7, 14)}[zone]
    if express:
        return (max(1, days[0] // 2), max(1, days[1] // 2))
    return days
