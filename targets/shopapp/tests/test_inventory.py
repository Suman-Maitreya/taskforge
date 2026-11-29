import pytest

from shop.inventory import Inventory, OutOfStock


def test_on_hand_and_available():
    inv = Inventory({"A": 5})
    assert inv.on_hand("A") == 5
    assert inv.available("A") == 5
    assert inv.on_hand("missing") == 0
    assert inv.available("missing") == 0


def test_restock():
    inv = Inventory({"A": 5})
    assert inv.restock("A", 3) == 8
    assert inv.restock("B", 2) == 2
    assert inv.on_hand("B") == 2


@pytest.mark.parametrize("qty", [0, -1])
def test_restock_rejects_non_positive(qty):
    with pytest.raises(ValueError):
        Inventory().restock("A", qty)


def test_reserve_reduces_available_not_on_hand():
    inv = Inventory({"A": 5})
    inv.reserve("A", 2)
    assert inv.available("A") == 3
    assert inv.on_hand("A") == 5


def test_reserve_exactly_all():
    inv = Inventory({"A": 2})
    inv.reserve("A", 2)
    assert inv.available("A") == 0


def test_reserve_too_many_reserves_nothing():
    inv = Inventory({"A": 2})
    inv.reserve("A", 1)
    with pytest.raises(OutOfStock):
        inv.reserve("A", 2)
    assert inv.available("A") == 1


def test_reserve_rejects_zero():
    with pytest.raises(ValueError):
        Inventory({"A": 2}).reserve("A", 0)


def test_release():
    inv = Inventory({"A": 5})
    inv.reserve("A", 3)
    inv.release("A", 1)
    assert inv.available("A") == 3
    inv.release("A", 2)
    assert inv.available("A") == 5


def test_release_more_than_reserved():
    inv = Inventory({"A": 5})
    inv.reserve("A", 1)
    with pytest.raises(ValueError):
        inv.release("A", 2)


def test_commit_removes_stock():
    inv = Inventory({"A": 5})
    inv.reserve("A", 2)
    inv.commit("A", 2)
    assert inv.on_hand("A") == 3
    assert inv.available("A") == 3


def test_commit_needs_reservation():
    inv = Inventory({"A": 5})
    with pytest.raises(ValueError):
        inv.commit("A", 1)
    assert inv.on_hand("A") == 5


def test_low_stock():
    inv = Inventory({"A": 5, "B": 1, "C": 3})
    inv.reserve("A", 3)
    assert inv.low_stock(2) == ["A", "B"]
    assert inv.low_stock(0) == []
    assert inv.low_stock(3) == ["A", "B", "C"]
