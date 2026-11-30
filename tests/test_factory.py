import json
import subprocess
import sys

import pytest

from taskforge.factory.check import added_line_ranges, feature_mutants
from taskforge.factory.edits import EditError, apply_edits, parse_edits
from taskforge.factory.generate import FeatureSpec, extract_json
from taskforge.factory.harbor import _GRADE, solution_patch
from taskforge.factory.pipeline import similarity
from taskforge.factory.repo import defined_names


def test_edits_apply_once_and_refuse_ambiguous(tmp_path):
    (tmp_path / "pkg").mkdir()
    (tmp_path / "pkg" / "m.py").write_text("a = 1\nb = 2\nb = 2\n")
    out = apply_edits(tmp_path, parse_edits([{"file": "pkg/m.py", "find": "a = 1", "replace": "a = 3"}]), ("pkg/",))
    assert out["pkg/m.py"].startswith("a = 3")
    with pytest.raises(EditError, match="2 times"):
        apply_edits(tmp_path, parse_edits([{"file": "pkg/m.py", "find": "b = 2", "replace": "x"}]), ("pkg/",))
    with pytest.raises(EditError, match="outside"):
        apply_edits(tmp_path, parse_edits([{"file": "tests/t.py", "find": "", "replace": "x"}]), ("pkg/",))
    new = apply_edits(tmp_path, parse_edits([{"file": "pkg/new.py", "find": "", "replace": "z = 1\n"}]), ("pkg/",))
    assert new == {"pkg/new.py": "z = 1\n"}


def test_defined_names_sees_params_attributes_and_functions():
    src = ("class Path:\n    name: str\n    def __init__(self, exists=False):\n        self.exists = exists\n"
           "        self.type = None\n    def convert(self, value):\n        pass\n\ndef echo(message=None):\n    pass\n")
    names = defined_names(src)
    assert {"Path", "Path.exists", "Path.type", "Path.name", "Path.convert", "echo", "echo.message"} <= names
    assert "Path.suffixes" not in names


def test_extract_json_tolerates_fences():
    assert extract_json('```json\n{"a": 1}\n```') == {"a": 1}
    assert extract_json('Here you go: [1, 2] done') == [1, 2]


def test_similarity_separates_different_features():
    a = FeatureSpec("a", "Restrict Path to file suffixes", "", ["suffixes are case-insensitive"], [], [])
    b = FeatureSpec("b", "Add aliases to command groups", "", ["groups resolve aliases to commands"], [], [])
    assert similarity(a, a) == 1.0
    assert similarity(a, b) < 0.2


def test_mutants_only_touch_added_lines():
    before = "def f(x):\n    return x\n"
    after = "def f(x):\n    if x > 3:\n        return 0\n    return x\n"
    assert added_line_ranges(before, after) == [(2, 3)]
    muts = feature_mutants(before, after)
    assert muts and all(2 <= m.line <= 3 for m in muts)


def test_solution_patch_marks_new_files(tmp_path):
    (tmp_path / "a.py").write_text("x = 1\n")
    patch = solution_patch(tmp_path, {"a.py": "x = 2\n", "b.py": "y = 1\n"})
    assert "--- a/a.py" in patch and "--- /dev/null\n+++ b/b.py" in patch


@pytest.mark.parametrize("outcomes,expected", [
    ({"t::new1": "passed", "t::new2": "passed", "t::old": "passed"}, 1.0),
    ({"t::new1": "passed", "t::new2": "failed", "t::old": "passed"}, 0.5),
    ({"t::new1": "passed", "t::new2": "passed", "t::old": "failed"}, 0.0),
    ({}, 0.0),
])
def test_grade_script(tmp_path, outcomes, expected):
    (tmp_path / "grade.py").write_text(_GRADE)
    (tmp_path / "fail_to_pass.json").write_text(json.dumps(["t::new1", "t::new2"]))
    (tmp_path / "pass_to_pass.json").write_text(json.dumps(["t::old"]))
    (tmp_path / "r.jsonl").write_text("".join(json.dumps({"nodeid": k, "outcome": v}) + "\n"
                                              for k, v in outcomes.items()))
    subprocess.run([sys.executable, str(tmp_path / "grade.py"), str(tmp_path / "r.jsonl"), str(tmp_path),
                    str(tmp_path / "reward.txt")], check=True, capture_output=True)
    assert float((tmp_path / "reward.txt").read_text()) == expected
