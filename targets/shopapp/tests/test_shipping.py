import pytest

from shop.shipping import billable_weight, delivery_days, shipping_cost


@pytest.mark.parametrize("grams,billed", [(0, 100), (1, 100), (100, 100), (101, 200), (999, 1000), (1000, 1000)])
def test_billable_weight(grams, billed):
    assert billable_weight(grams) == billed


def test_billable_weight_negative():
    with pytest.raises(ValueError):
        billable_weight(-1)


def test_base_price_covers_first_kilo():
    assert shipping_cost(1000, "local", 0) == 499
    assert shipping_cost(400, "domestic", 0) == 799
    assert shipping_cost(1000, "international", 0) == 1999


def test_surcharge_per_started_500g():
    assert shipping_cost(1001, "domestic", 0) == 799 + 150
    assert shipping_cost(1500, "domestic", 0) == 799 + 150
    assert shipping_cost(1501, "domestic", 0) == 799 + 300
    assert shipping_cost(3000, "international", 0) == 1999 + 4 * 500


def test_free_shipping_threshold():
    assert shipping_cost(800, "domestic", 5000) == 0
    assert shipping_cost(800, "domestic", 4999) == 799
    assert shipping_cost(800, "local", 9000) == 0
    assert shipping_cost(800, "international", 9000) == 1999


def test_express_doubles_and_is_never_free():
    assert shipping_cost(800, "local", 0, express=True) == 998
    assert shipping_cost(800, "domestic", 10000, express=True) == 1598


def test_unknown_zone():
    with pytest.raises(KeyError):
        shipping_cost(100, "moon", 0)


def test_delivery_days():
    assert delivery_days("local") == (1, 2)
    assert delivery_days("domestic") == (3, 5)
    assert delivery_days("international", express=True) == (3, 7)
    assert delivery_days("local", express=True) == (1, 1)
