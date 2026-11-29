import pytest

from shop.tax import is_exempt, rate_for, tax_for_lines


def test_rate_for():
    assert rate_for("CA") == 7.25
    assert rate_for("ny") == 4.0
    assert rate_for("OR") == 0.0
    with pytest.raises(KeyError):
        rate_for("ZZ")


def test_is_exempt():
    assert is_exempt("CA", "grocery")
    assert not is_exempt("CA", "clothing")
    assert is_exempt("ny", "clothing")
    assert not is_exempt("WA", "grocery")


def test_tax_for_lines_skips_exempt():
    lines = [("clothing", 10000), ("grocery", 5000)]
    assert tax_for_lines("CA", lines) == 725
    assert tax_for_lines("NY", lines) == 0
    assert tax_for_lines("WA", lines) == 975


def test_tax_rounds_once_on_total():
    # 3 x 1.45 = 4.35 at 7.25% would be 0.10 + 0.10 + 0.10 rounded per line
    lines = [("home", 145)] * 3
    assert tax_for_lines("CA", lines) == 32


def test_tax_no_lines():
    assert tax_for_lines("TX", []) == 0
