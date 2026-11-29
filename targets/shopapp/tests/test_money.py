import pytest

from shop.money import format_cents, percent_of, split_evenly, to_cents


@pytest.mark.parametrize("text,cents", [
    ("12.50", 1250), ("12.5", 1250), ("12", 1200), ("$1,299.99", 129999),
    ("0.07", 7), (" 3.10 ", 310), ("-5.25", -525),
])
def test_to_cents_strings(text, cents):
    assert to_cents(text) == cents


def test_to_cents_numbers():
    assert to_cents(12) == 1200
    assert to_cents(19.99) == 1999
    assert to_cents(0.1 + 0.2) == 30


@pytest.mark.parametrize("bad", ["", "abc", "1.234", "1.2.3", "$"])
def test_to_cents_rejects(bad):
    with pytest.raises(ValueError):
        to_cents(bad)


@pytest.mark.parametrize("cents,text", [
    (0, "$0.00"), (5, "$0.05"), (1250, "$12.50"), (129999, "$1,299.99"),
    (100000000, "$1,000,000.00"), (-500, "-$5.00"),
])
def test_format_cents(cents, text):
    assert format_cents(cents) == text


def test_percent_of_rounds_half_up():
    assert percent_of(1000, 10) == 100
    assert percent_of(999, 10) == 100      # 99.9
    assert percent_of(1005, 10) == 101     # 100.5 rounds up
    assert percent_of(1004, 10) == 100
    assert percent_of(1234, 7.25) == 89    # 89.465
    assert percent_of(0, 50) == 0


def test_percent_of_negative():
    assert percent_of(-1005, 10) == -101


def test_split_evenly():
    assert split_evenly(100, 3) == [34, 33, 33]
    assert split_evenly(10, 5) == [2, 2, 2, 2, 2]
    assert split_evenly(2, 4) == [1, 1, 0, 0]
    assert sum(split_evenly(1001, 7)) == 1001


def test_split_evenly_rejects_zero_parts():
    with pytest.raises(ValueError):
        split_evenly(100, 0)
