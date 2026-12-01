from pathlib import Path

from taskforge.factory.finish import narrow_pass_to_pass


def test_narrow_keeps_image_passes_and_new_test_files(tmp_path: Path):
    (tmp_path / "tests").mkdir()
    (tmp_path / "tests" / "test_termui.py").write_text("")
    p2p = ["tests/test_termui.py::test_pager", "tests/test_termui.py::test_echo",
           "tests/test_tf_new.py::test_default_unchanged"]
    env = {"tests/test_termui.py::test_echo"}
    assert narrow_pass_to_pass(p2p, env, tmp_path) == [
        "tests/test_termui.py::test_echo", "tests/test_tf_new.py::test_default_unchanged"]
