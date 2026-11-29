from datetime import date

import pytest

from shop.discounts import (CodeBook, DiscountCode, InvalidCode, best_combination,
                            bogo_discount, discount_amount, eligible_subtotal)

TODAY = date(2026, 12, 1)


def test_is_active_window_inclusive():
    c = DiscountCode("X", "percent", 10, starts=date(2026, 12, 1), expires=date(2026, 12, 31))
    assert c.is_active(date(2026, 12, 1))
    assert c.is_active(date(2026, 12, 31))
    assert not c.is_active(date(2026, 11, 30))
    assert not c.is_active(date(2027, 1, 1))


def test_is_active_max_uses():
    c = DiscountCode("X", "fixed", 100, max_uses=2, uses=1)
    assert c.is_active(TODAY)
    c.uses = 2
    assert not c.is_active(TODAY)


def test_is_active_no_limits():
    assert DiscountCode("X", "percent", 5).is_active(TODAY)


def test_eligible_subtotal(cart):
    cart.add("TSH-1", 2)   # clothing 3000
    cart.add("MUG-1")      # kitchen 899
    assert eligible_subtotal(DiscountCode("A", "percent", 10), cart) == 3899
    assert eligible_subtotal(DiscountCode("A", "percent", 10, category="clothing"), cart) == 3000
    assert eligible_subtotal(DiscountCode("A", "percent", 10, category="toys"), cart) == 0


def test_percent_discount(cart):
    cart.add("JNS-1")      # 4999
    assert discount_amount(DiscountCode("P", "percent", 20), cart) == 1000   # 999.8


def test_percent_discount_category_only(cart):
    cart.add("JNS-1")
    cart.add("LMP-1")
    assert discount_amount(DiscountCode("P", "percent", 10, category="home"), cart) == 350


def test_fixed_discount_capped_at_subtotal(cart):
    cart.add("TEA-1")      # 650
    assert discount_amount(DiscountCode("F", "fixed", 500), cart) == 500
    assert discount_amount(DiscountCode("F", "fixed", 2000), cart) == 650


def test_free_shipping_code_takes_nothing(cart):
    cart.add("TEA-1")
    assert discount_amount(DiscountCode("S", "free_shipping"), cart) == 0


def test_unknown_kind(cart):
    cart.add("TEA-1")
    with pytest.raises(ValueError):
        discount_amount(DiscountCode("Z", "mystery"), cart)


def test_bogo_buy_two_get_one(cart):
    cart.add("TSH-1", 3)   # 3 x 1500
    code = DiscountCode("B", "bogo", buy=2, get=1)
    assert bogo_discount(code, cart) == 1500


def test_bogo_cheapest_free_in_each_group(cart):
    cart.add("JNS-1", 2)   # 4999, 4999
    cart.add("TSH-1", 2)   # 1500, 1500
    cart.add("TEA-1", 2)   # 650, 650
    code = DiscountCode("B", "bogo", buy=2, get=1)
    # sorted high to low: 4999 4999 1500 | 1500 650 650 -> free 1500 + 650
    assert bogo_discount(code, cart) == 2150


def test_bogo_incomplete_group_gets_nothing(cart):
    cart.add("TSH-1", 2)
    assert bogo_discount(DiscountCode("B", "bogo", buy=2, get=1), cart) == 0


def test_bogo_category(cart):
    cart.add("TSH-1", 2)
    cart.add("LMP-1", 2)
    code = DiscountCode("B", "bogo", buy=1, get=1, category="clothing")
    assert bogo_discount(code, cart) == 1500
    assert discount_amount(code, cart) == 1500


def test_bogo_rejects_bad_config(cart):
    cart.add("TSH-1", 2)
    with pytest.raises(ValueError):
        bogo_discount(DiscountCode("B", "bogo", buy=0, get=1), cart)


def test_codebook_lookup_ignores_case_and_space():
    book = CodeBook()
    book.add(DiscountCode("Save10", "percent", 10))
    assert book.lookup("  save10 ").code == "Save10"
    with pytest.raises(InvalidCode):
        book.lookup("SAVE20")


def test_validate_ok(cart):
    book = CodeBook()
    book.add(DiscountCode("SAVE10", "percent", 10, min_subtotal=2000))
    cart.add("JNS-1")
    assert book.validate("save10", cart, TODAY).code == "SAVE10"


def test_validate_min_subtotal(cart):
    book = CodeBook()
    book.add(DiscountCode("SAVE10", "percent", 10, min_subtotal=2000))
    cart.add("TSH-1")
    with pytest.raises(InvalidCode, match="subtotal"):
        book.validate("SAVE10", cart, TODAY)
    cart.add("BAG-1")        # 1500 + 1200 = 2700
    assert book.validate("SAVE10", cart, TODAY)


def test_validate_min_subtotal_exact(cart):
    book = CodeBook()
    book.add(DiscountCode("SAVE", "percent", 10, min_subtotal=1500))
    cart.add("TSH-1")        # exactly 1500
    assert book.validate("SAVE", cart, TODAY)


def test_validate_expired(cart):
    book = CodeBook()
    book.add(DiscountCode("OLD", "percent", 10, expires=date(2026, 1, 1)))
    cart.add("TSH-1")
    with pytest.raises(InvalidCode, match="not active"):
        book.validate("OLD", cart, TODAY)


def test_validate_category_must_be_in_cart(cart):
    book = CodeBook()
    book.add(DiscountCode("HOME", "percent", 10, category="home"))
    cart.add("TSH-1")
    with pytest.raises(InvalidCode, match="only applies"):
        book.validate("HOME", cart, TODAY)


def test_best_combination_prefers_bigger_single(cart):
    cart.add("JNS-1", 2)     # 9998
    a = DiscountCode("A", "percent", 5, stackable=True)       # 500
    b = DiscountCode("B", "fixed", 300, stackable=True)       # 300
    c = DiscountCode("C", "percent", 25)                      # 2500
    chosen, total = best_combination([a, b, c], cart)
    assert [x.code for x in chosen] == ["C"] and total == 2500


def test_best_combination_prefers_stack(cart):
    cart.add("JNS-1", 2)     # 9998
    a = DiscountCode("A", "percent", 10, stackable=True)      # 1000
    b = DiscountCode("B", "fixed", 1000, stackable=True)      # 1000
    c = DiscountCode("C", "percent", 15)                      # 1500
    chosen, total = best_combination([a, b, c], cart)
    assert [x.code for x in chosen] == ["A", "B"] and total == 2000


def test_best_combination_never_exceeds_subtotal(cart):
    cart.add("TEA-1")        # 650
    a = DiscountCode("A", "fixed", 500, stackable=True)
    b = DiscountCode("B", "fixed", 500, stackable=True)
    chosen, total = best_combination([a, b], cart)
    assert total == 650


def test_best_combination_empty(cart):
    cart.add("TEA-1")
    assert best_combination([], cart) == ([], 0)
