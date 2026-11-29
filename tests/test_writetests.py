import ast

from taskforge.writetests import remove_tests, split_selector, group_by_file

MOD = '''\
import pytest


def helper():
    return 1


@pytest.mark.parametrize("x", [1, 2])
def test_a(x):
    assert x


def test_b():
    assert helper() == 1


class TestThing:
    def test_c(self):
        assert True

    def test_d(self):
        assert True


class TestOther:
    def test_e(self):
        assert True
'''


def test_split_selector():
    assert split_selector("tests/t.py::test_a[1]") == ("tests/t.py", None, "test_a")
    assert split_selector("tests/t.py::TestX::test_y") == ("tests/t.py", "TestX", "test_y")


def test_group_by_file():
    got = group_by_file(["a.py::test_x[1]", "a.py::test_x[2]", "b.py::K::test_y"])
    assert got == {"a.py": {(None, "test_x")}, "b.py": {("K", "test_y")}}


def test_remove_tests_keeps_the_rest():
    out = remove_tests(MOD, {(None, "test_a"), ("TestThing", "test_c")})
    tree = ast.parse(out)
    names = {n.name for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef))}
    assert names == {"helper", "test_b", "TestThing", "TestOther"}
    assert "parametrize" not in out          # the decorator went with its test
    assert "def test_d" in out and "def test_c" not in out
    assert "\n\n\n\n" not in out


def test_remove_tests_empties_class_safely():
    out = remove_tests(MOD, {("TestOther", "test_e")})
    ast.parse(out)
    assert "class TestOther:\n    pass" in out
