import pytest

from shop.cart import Cart
from shop.catalog import Catalog, Product


@pytest.fixture
def catalog():
    return Catalog([
        Product("TSH-1", "Plain T-Shirt", 1500, "clothing", 200, frozenset({"cotton"})),
        Product("JNS-1", "Slim Jeans", 4999, "clothing", 700, frozenset({"denim"})),
        Product("MUG-1", "Coffee Mug", 899, "kitchen", 350, frozenset({"gift"})),
        Product("TEA-1", "Green Tea", 650, "grocery", 100, frozenset({"gift", "organic"})),
        Product("BAG-1", "Canvas Tote Bag", 1200, "accessories", 150, frozenset({"cotton", "gift"})),
        Product("LMP-1", "Desk Lamp", 3499, "home", 1800),
    ])


@pytest.fixture
def cart(catalog):
    return Cart(catalog)
