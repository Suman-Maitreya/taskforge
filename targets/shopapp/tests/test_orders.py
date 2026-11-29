from datetime import date

import pytest

from shop.discounts import CodeBook, DiscountCode, InvalidCode
from shop.inventory import Inventory, OutOfStock
from shop.orders import Checkout, Order, allocate_discount

TODAY = date(2026, 12, 1)


@pytest.fixture
def shop_setup():
    inv = Inventory({"TSH-1": 10, "JNS-1": 2, "MUG-1": 5, "TEA-1": 20, "BAG-1": 3, "LMP-1": 1})
    book = CodeBook()
    book.add(DiscountCode("SAVE10", "percent", 10))
    book.add(DiscountCode("FIVER", "fixed", 500, stackable=True))
    book.add(DiscountCode("SHIPFREE", "free_shipping", stackable=True))
    book.add(DiscountCode("ONCE", "fixed", 100, max_uses=1))
    return inv, book


def test_order_total():
    o = Order(1, [], subtotal=10000, discount=1000, shipping=500, tax=650)
    assert o.total == 10150


def test_order_status_flow():
    o = Order(1, [], 0, 0, 0, 0)
    o.advance("paid")
    o.advance("shipped")
    o.advance("delivered")
    assert o.status == "delivered"


@pytest.mark.parametrize("path,bad", [([], "shipped"), (["paid", "shipped"], "cancelled"),
                                      (["cancelled"], "paid"), ([], "delivered")])
def test_order_bad_transitions(path, bad):
    o = Order(1, [], 0, 0, 0, 0)
    for s in path:
        o.advance(s)
    with pytest.raises(ValueError):
        o.advance(bad)


def test_allocate_discount_proportional():
    assert allocate_discount(1000, [("a", 3000), ("b", 1000)]) == [750, 250]


def test_allocate_discount_leftover_to_largest():
    shares = allocate_discount(100, [("a", 1), ("b", 1), ("c", 1)])
    assert shares == [34, 33, 33]
    shares = allocate_discount(10, [("a", 100), ("b", 300), ("c", 200)])
    assert shares == [1, 6, 3]


def test_allocate_discount_zero_total():
    assert allocate_discount(0, [("a", 0), ("b", 0)]) == [0, 0]


def test_price_simple(cart, shop_setup):
    inv, book = shop_setup
    cart.add("TSH-1", 2)                 # clothing 3000, 400 g
    order = Checkout(inv, book, "CA", "domestic").price(cart, [], TODAY)
    assert order.subtotal == 3000
    assert order.discount == 0
    assert order.shipping == 799
    assert order.tax == 218              # 7.25% of 3000 = 217.5
    assert order.total == 3000 + 799 + 218


def test_price_with_percent_code(cart, shop_setup):
    inv, book = shop_setup
    cart.add("JNS-1")                    # 4999
    cart.add("TEA-1")                    # 650 grocery (exempt in CA)
    order = Checkout(inv, book, "CA", "domestic").price(cart, ["save10"], TODAY)
    assert order.discount == 565         # 10% of 5649 = 564.9
    assert order.codes == ["SAVE10"]
    # discount split: jeans 4999/5649 of 565 = 500 (499.98 -> 499 + leftover 1), tea 65
    assert order.tax == percent_of_expected(4999 - 500, 7.25)


def percent_of_expected(cents, rate):
    exact = cents * rate / 100
    return int(exact + 0.5)


def test_price_free_shipping_uses_discounted_subtotal(cart, shop_setup):
    inv, book = shop_setup
    cart.add("TSH-1", 3)                 # 4500, 600 g
    cart.add("MUG-1")                    # 899, 350 g -> 5399
    co = Checkout(inv, book, "OR", "domestic")
    assert co.price(cart, [], TODAY).shipping == 0
    assert co.price(cart, ["FIVER"], TODAY).shipping == 799    # 4899 is under the threshold


def test_price_free_shipping_code(cart, shop_setup):
    inv, book = shop_setup
    cart.add("LMP-1")                    # 1800 g
    order = Checkout(inv, book, "OR", "international").price(cart, ["SHIPFREE"], TODAY)
    assert order.shipping == 0
    assert order.discount == 0


def test_price_stacks_stackable_codes(cart, shop_setup):
    inv, book = shop_setup
    cart.add("LMP-1")                    # 3499
    order = Checkout(inv, book, "OR", "local").price(cart, ["FIVER", "SHIPFREE"], TODAY)
    assert order.discount == 500
    assert order.shipping == 0
    assert sorted(order.codes) == ["FIVER", "SHIPFREE"]


def test_price_express(cart, shop_setup):
    inv, book = shop_setup
    cart.add("JNS-1", 2)                 # 9998, 1400 g
    order = Checkout(inv, book, "TX", "domestic").price(cart, [], TODAY, express=True)
    assert order.shipping == (799 + 150) * 2


def test_price_empty_cart(cart, shop_setup):
    inv, book = shop_setup
    with pytest.raises(ValueError):
        Checkout(inv, book, "CA", "local").price(cart, [], TODAY)


def test_price_invalid_code(cart, shop_setup):
    inv, book = shop_setup
    cart.add("TEA-1")
    with pytest.raises(InvalidCode):
        Checkout(inv, book, "CA", "local").price(cart, ["BOGUS"], TODAY)


def test_price_does_not_touch_stock(cart, shop_setup):
    inv, book = shop_setup
    cart.add("JNS-1", 2)
    Checkout(inv, book, "CA", "local").price(cart, [], TODAY)
    assert inv.available("JNS-1") == 2


def test_place_reserves_stock_and_numbers_orders(cart, shop_setup):
    inv, book = shop_setup
    cart.add("TSH-1", 3)
    cart.add("MUG-1", 2)
    co = Checkout(inv, book, "CA", "local")
    first = co.place(cart, [], TODAY)
    second = co.place(cart, [], TODAY)
    assert (first.number, second.number) == (1000, 1001)
    assert inv.available("TSH-1") == 4
    assert inv.available("MUG-1") == 1
    assert first.items == [("TSH-1", 3, 1500), ("MUG-1", 2, 899)]


def test_place_out_of_stock_reserves_nothing(cart, shop_setup):
    inv, book = shop_setup
    cart.add("TSH-1", 2)
    cart.add("LMP-1", 2)                 # only 1 in stock
    with pytest.raises(OutOfStock):
        Checkout(inv, book, "CA", "local").place(cart, [], TODAY)
    assert inv.available("TSH-1") == 10
    assert inv.available("LMP-1") == 1


def test_place_counts_code_uses(cart, shop_setup):
    inv, book = shop_setup
    cart.add("TEA-1")
    co = Checkout(inv, book, "CA", "local")
    co.place(cart, ["ONCE"], TODAY)
    assert book.lookup("ONCE").uses == 1
    with pytest.raises(InvalidCode):
        co.place(cart, ["ONCE"], TODAY)
