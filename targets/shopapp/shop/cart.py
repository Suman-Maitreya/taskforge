"""A shopping cart of catalog products."""
from __future__ import annotations

from dataclasses import dataclass

from .catalog import Catalog, Product

MAX_QTY_PER_LINE = 99


@dataclass
class Line:
    product: Product
    qty: int

    @property
    def total(self) -> int:
        return self.product.price * self.qty


class Cart:
    def __init__(self, catalog: Catalog):
        self.catalog = catalog
        self._lines: dict[str, Line] = {}

    def add(self, sku: str, qty: int = 1) -> Line:
        """Add ``qty`` of a product, merging with an existing line. A line may hold
        at most ``MAX_QTY_PER_LINE`` units."""
        if qty <= 0:
            raise ValueError("quantity must be positive")
        product = self.catalog.get(sku)
        line = self._lines.get(sku)
        new_qty = qty + (line.qty if line else 0)
        if new_qty > MAX_QTY_PER_LINE:
            raise ValueError(f"at most {MAX_QTY_PER_LINE} per line")
        if line:
            line.qty = new_qty
        else:
            line = self._lines[sku] = Line(product, qty)
        return line

    def set_qty(self, sku: str, qty: int) -> None:
        """Set a line's quantity; 0 removes the line."""
        if sku not in self._lines:
            raise KeyError(sku)
        if qty < 0 or qty > MAX_QTY_PER_LINE:
            raise ValueError("quantity out of range")
        if qty == 0:
            del self._lines[sku]
        else:
            self._lines[sku].qty = qty

    def remove(self, sku: str) -> None:
        self._lines.pop(sku, None)

    def lines(self) -> list[Line]:
        """Lines in the order they were first added."""
        return list(self._lines.values())

    def item_count(self) -> int:
        return sum(l.qty for l in self._lines.values())

    def subtotal(self) -> int:
        """Sum of line totals in cents, before discounts, tax and shipping."""
        return sum(l.total for l in self._lines.values())

    def weight(self) -> int:
        """Total weight in grams."""
        return sum(l.product.weight_grams * l.qty for l in self._lines.values())

    def is_empty(self) -> bool:
        return not self._lines
