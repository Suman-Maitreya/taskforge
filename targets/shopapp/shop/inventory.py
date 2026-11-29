"""Stock levels and reservations."""
from __future__ import annotations


class OutOfStock(Exception):
    pass


class Inventory:
    def __init__(self, stock: dict[str, int] | None = None):
        self._stock: dict[str, int] = dict(stock or {})
        self._reserved: dict[str, int] = {}

    def on_hand(self, sku: str) -> int:
        return self._stock.get(sku, 0)

    def available(self, sku: str) -> int:
        """Units that can still be sold: on hand minus reserved."""
        return self._stock.get(sku, 0) - self._reserved.get(sku, 0)

    def restock(self, sku: str, qty: int) -> int:
        """Add ``qty`` units and return the new on-hand count."""
        if qty <= 0:
            raise ValueError("restock quantity must be positive")
        self._stock[sku] = self._stock.get(sku, 0) + qty
        return self._stock[sku]

    def reserve(self, sku: str, qty: int) -> None:
        """Hold ``qty`` units for a pending order. Raises ``OutOfStock`` if fewer
        than ``qty`` are available; nothing is reserved in that case."""
        if qty <= 0:
            raise ValueError("quantity must be positive")
        if self.available(sku) < qty:
            raise OutOfStock(f"only {self.available(sku)} of {sku} available")
        self._reserved[sku] = self._reserved.get(sku, 0) + qty

    def release(self, sku: str, qty: int) -> None:
        """Give back ``qty`` reserved units (e.g. a cancelled order)."""
        held = self._reserved.get(sku, 0)
        if qty > held:
            raise ValueError(f"only {held} of {sku} reserved")
        if qty == held:
            del self._reserved[sku]
        else:
            self._reserved[sku] = held - qty

    def commit(self, sku: str, qty: int) -> None:
        """Turn ``qty`` reserved units into a sale: remove them from stock."""
        self.release(sku, qty)
        self._stock[sku] -= qty

    def low_stock(self, threshold: int) -> list[str]:
        """SKUs whose available count is at or below ``threshold``, sorted."""
        return sorted(sku for sku in self._stock if self.available(sku) <= threshold)
