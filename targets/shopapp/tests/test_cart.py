import pytest

from shop.cart import MAX_QTY_PER_LINE, Cart


def test_add_new_line(cart):
    line = cart.add("TSH-1", 2)
    assert line.qty == 2
    assert line.total == 3000


def test_add_merges_lines(cart):
    cart.add("TSH-1")
    cart.add("TSH-1", 3)
    assert len(cart.lines()) == 1
    assert cart.lines()[0].qty == 4


def test_add_unknown_sku(cart):
    with pytest.raises(KeyError):
        cart.add("NOPE")


@pytest.mark.parametrize("qty", [0, -2])
def test_add_rejects_bad_qty(cart, qty):
    with pytest.raises(ValueError):
        cart.add("TSH-1", qty)


def test_add_max_per_line(cart):
    cart.add("MUG-1", MAX_QTY_PER_LINE)
    with pytest.raises(ValueError):
        cart.add("MUG-1", 1)
    assert cart.lines()[0].qty == MAX_QTY_PER_LINE


def test_set_qty(cart):
    cart.add("TSH-1", 2)
    cart.set_qty("TSH-1", 5)
    assert cart.item_count() == 5
    cart.set_qty("TSH-1", 0)
    assert cart.is_empty()


def test_set_qty_errors(cart):
    with pytest.raises(KeyError):
        cart.set_qty("TSH-1", 1)
    cart.add("TSH-1")
    with pytest.raises(ValueError):
        cart.set_qty("TSH-1", -1)
    with pytest.raises(ValueError):
        cart.set_qty("TSH-1", MAX_QTY_PER_LINE + 1)


def test_remove(cart):
    cart.add("TSH-1")
    cart.remove("TSH-1")
    cart.remove("TSH-1")  # removing twice is fine
    assert cart.is_empty()


def test_lines_keep_insertion_order(cart):
    for sku in ["MUG-1", "TSH-1", "TEA-1"]:
        cart.add(sku)
    cart.add("MUG-1")
    assert [l.product.sku for l in cart.lines()] == ["MUG-1", "TSH-1", "TEA-1"]


def test_totals(cart):
    cart.add("TSH-1", 2)   # 3000, 400 g
    cart.add("MUG-1", 1)   # 899, 350 g
    assert cart.item_count() == 3
    assert cart.subtotal() == 3899
    assert cart.weight() == 750


def test_empty_cart(catalog):
    c = Cart(catalog)
    assert c.is_empty()
    assert c.subtotal() == 0 and c.weight() == 0 and c.item_count() == 0
