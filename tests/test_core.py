import ast
from pathlib import Path

import pytest

from taskforge.candidates import find_candidates
from taskforge.patching import PatchError, apply_patch, make_patch
from taskforge.remove import stub_source
from taskforge.testmap import context_to_selector
from taskforge.validate import matches

TOY = '''\
def add(a, b):
    """Add two numbers."""
    total = a + b
    if total < 0:
        total = 0
    return total


class Box:
    def size(self):
        return 1

    def grow(self, n):
        x = n
        y = x * 2
        return y
'''


@pytest.fixture
def toy(tmp_path):
    (tmp_path / "pkg").mkdir()
    (tmp_path / "pkg" / "toy.py").write_text(TOY)
    tmap = {"pkg/toy.py": {3: ["tests/test_toy.py::test_add"], 14: ["tests/test_toy.py::test_grow"]}}
    return tmp_path, tmap


def test_candidates_skip_small_and_link_tests(toy):
    root, tmap = toy
    cands, rejected = find_candidates(root, ["pkg/toy.py"], tmap)
    names = {c.qualname: c for c in cands}
    assert set(names) == {"add", "Box.grow"}
    assert names["add"].tests == ["tests/test_toy.py::test_add"]
    assert names["add"].docstring == "Add two numbers."
    assert any(r["qualname"] == "Box.size" for r in rejected)


@pytest.mark.parametrize("keep_doc", [True, False])
def test_stub_is_valid_python_and_keeps_signature(toy, keep_doc):
    root, tmap = toy
    cands, _ = find_candidates(root, ["pkg/toy.py"], tmap)
    add = next(c for c in cands if c.qualname == "add")
    out = stub_source(TOY, add, keep_docstring=keep_doc)
    ast.parse(out)
    assert "def add(a, b):" in out
    assert "total = a + b" not in out
    assert ('"""Add two numbers."""' in out) == keep_doc
    assert "class Box:" in out and "y = x * 2" in out


def test_patch_roundtrip(toy):
    root, tmap = toy
    cands, _ = find_candidates(root, ["pkg/toy.py"], tmap)
    for c in cands:
        stub = stub_source(TOY, c)
        fwd, back = make_patch("pkg/toy.py", TOY, stub), make_patch("pkg/toy.py", stub, TOY)
        assert apply_patch({"pkg/toy.py": TOY}, fwd)["pkg/toy.py"] == stub
        assert apply_patch({"pkg/toy.py": stub}, back)["pkg/toy.py"] == TOY


def test_patch_rejects_wrong_base(toy):
    root, tmap = toy
    cands, _ = find_candidates(root, ["pkg/toy.py"], tmap)
    fwd = make_patch("pkg/toy.py", TOY, stub_source(TOY, cands[0]))
    with pytest.raises(PatchError):
        apply_patch({"pkg/toy.py": TOY.replace("total", "sum_")}, fwd)


def test_context_to_selector(tmp_path):
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_a.py").write_text("")
    assert context_to_selector("tests.test_a.test_x", tmp_path) == "tests/test_a.py::test_x"
    assert context_to_selector("tests.test_a.TestK.test_y", tmp_path) == "tests/test_a.py::TestK::test_y"
    assert context_to_selector("nope.test_z", tmp_path) is None


def test_selector_matching():
    sels = ["tests/test_a.py::test_x", "tests/test_a.py::TestK"]
    assert matches("tests/test_a.py::test_x[json]", sels)
    assert matches("tests/test_a.py::TestK::test_y", sels)
    assert not matches("tests/test_a.py::test_xy", sels)


def test_multi_file_patch_with_removed_dash_lines():
    a = "x = 1\n-- not a header\ny = 2\n"
    b = "one\ntwo\n"
    a2 = "x = 1\ny = 2\n"
    b2 = "one\n2\n"
    patch = make_patch("a.py", a, a2) + make_patch("b.py", b, b2)
    assert apply_patch({"a.py": a, "b.py": b}, patch) == {"a.py": a2, "b.py": b2}


def test_patch_creates_new_file():
    patch = "--- /dev/null\n+++ b/new.py\n@@ -0,0 +1,2 @@\n+a\n+b\n"
    assert apply_patch({}, patch) == {"new.py": "a\nb\n"}


def test_report_renders_sample(tmp_path):
    import shutil
    from taskforge.report import render
    src = Path(__file__).resolve().parent.parent / "samples" / "shopapp"
    out = tmp_path / "out"
    shutil.copytree(src, out)
    page = render(str(out), compare=str(src))
    assert "identical, every file has the same SHA-256" in page
    assert page.count('<details class="task"') == len(list((out / "tasks").iterdir()))


def test_run_tests_marks_a_hanging_suite_as_timed_out(tmp_path):
    from taskforge.runner import TIMEOUT_NODE, run_tests
    (tmp_path / "test_hang.py").write_text("import time\n\ndef test_hang():\n    time.sleep(30)\n")
    run = run_tests(tmp_path, ["test_hang.py"], timeout=3)
    assert run.timed_out
    assert TIMEOUT_NODE in run.failed()
    assert not run.passed()


def test_a_skipif_test_is_reported_as_skipped(tmp_path):
    from taskforge.runner import run_tests
    (tmp_path / "test_skip.py").write_text(
        "import pytest\n\n@pytest.mark.skipif(True, reason='x')\ndef test_s():\n    pass\n")
    run = run_tests(tmp_path, ["test_skip.py"])
    assert run.outcomes == {"test_skip.py::test_s": "skipped"}
    assert not run.failed()
