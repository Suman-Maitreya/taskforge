import pytest

from shop.catalog import Catalog, Product


def test_add_and_get():
    c = Catalog()
    p = Product("A", "Apple", 100)
    c.add(p)
    assert c.get("A") is p
    assert "A" in c and "B" not in c
    assert len(c) == 1


def test_duplicate_sku_rejected():
    c = Catalog([Product("A", "Apple", 100)])
    with pytest.raises(ValueError):
        c.add(Product("A", "Avocado", 200))


def test_negative_price_rejected():
    with pytest.raises(ValueError):
        Catalog().add(Product("A", "Apple", -1))


def test_free_product_allowed():
    c = Catalog()
    c.add(Product("F", "Free Sticker", 0))
    assert c.get("F").price == 0


def test_get_unknown(catalog):
    with pytest.raises(KeyError):
        catalog.get("NOPE")


def test_search_case_insensitive_sorted(catalog):
    names = [p.name for p in catalog.search("T")]
    assert names == sorted(names)
    assert [p.sku for p in catalog.search("  MUG ")] == ["MUG-1"]
    assert catalog.search("zebra") == []


def test_search_matches_substring(catalog):
    assert [p.sku for p in catalog.search("shirt")] == ["TSH-1"]
    assert {p.sku for p in catalog.search("ea")} == {"TEA-1", "JNS-1"}


def test_in_category_cheapest_first(catalog):
    assert [p.sku for p in catalog.in_category("clothing")] == ["TSH-1", "JNS-1"]
    assert catalog.in_category("toys") == []


def test_in_category_ties_by_sku():
    c = Catalog([Product("B", "b", 100, "x"), Product("A", "a", 100, "x"), Product("C", "c", 50, "x")])
    assert [p.sku for p in c.in_category("x")] == ["C", "A", "B"]


def test_with_tag(catalog):
    assert [p.sku for p in catalog.with_tag("gift")] == ["BAG-1", "MUG-1", "TEA-1"]
    assert [p.sku for p in catalog.with_tag("denim")] == ["JNS-1"]
    assert catalog.with_tag("nothing") == []


def test_price_range_inclusive(catalog):
    assert [p.sku for p in catalog.price_range(899, 1500)] == ["MUG-1", "BAG-1", "TSH-1"]
    assert [p.sku for p in catalog.price_range(0, 650)] == ["TEA-1"]
    assert catalog.price_range(10000, 20000) == []


def test_price_range_rejects_inverted(catalog):
    with pytest.raises(ValueError):
        catalog.price_range(500, 100)
