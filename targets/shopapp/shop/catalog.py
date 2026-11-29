"""Products and the catalog that holds them."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: int               # cents
    category: str = "general"
    weight_grams: int = 0
    tags: frozenset[str] = field(default_factory=frozenset)


class Catalog:
    def __init__(self, products: list[Product] | None = None):
        self._products: dict[str, Product] = {}
        for p in products or []:
            self.add(p)

    def add(self, product: Product) -> None:
        """Add a product. SKUs are unique and prices may not be negative."""
        if product.sku in self._products:
            raise ValueError(f"duplicate SKU {product.sku}")
        if product.price < 0:
            raise ValueError("price cannot be negative")
        self._products[product.sku] = product

    def get(self, sku: str) -> Product:
        """Return the product with this SKU, or raise ``KeyError``."""
        try:
            return self._products[sku]
        except KeyError:
            raise KeyError(f"unknown SKU {sku}") from None

    def __contains__(self, sku: str) -> bool:
        return sku in self._products

    def __len__(self) -> int:
        return len(self._products)

    def search(self, text: str) -> list[Product]:
        """Products whose name contains ``text`` (case-insensitive), sorted by name."""
        needle = text.lower().strip()
        hits = [p for p in self._products.values() if needle in p.name.lower()]
        return sorted(hits, key=lambda p: p.name)

    def in_category(self, category: str) -> list[Product]:
        """Products in ``category``, cheapest first, ties broken by SKU."""
        hits = [p for p in self._products.values() if p.category == category]
        return sorted(hits, key=lambda p: (p.price, p.sku))

    def with_tag(self, tag: str) -> list[Product]:
        """Products carrying ``tag``, sorted by SKU."""
        return sorted((p for p in self._products.values() if tag in p.tags),
                      key=lambda p: p.sku)

    def price_range(self, low: int, high: int) -> list[Product]:
        """Products priced from ``low`` to ``high`` cents inclusive, cheapest first."""
        if low > high:
            raise ValueError("low must not exceed high")
        hits = [p for p in self._products.values() if low <= p.price <= high]
        return sorted(hits, key=lambda p: (p.price, p.sku))
