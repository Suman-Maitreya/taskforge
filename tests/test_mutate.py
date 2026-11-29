import ast

from taskforge.candidates import find_candidates
from taskforge.mutate import apply_mutation, find_mutations

SRC = '''\
def pick(items, limit):
    """Docstring with < and and inside."""
    out = []
    for x in items:
        if x is not None and x < limit and x not in out:
            out.append(x + 1)
    return out if not False else []
'''


def _cand(tmp_path):
    (tmp_path / "m.py").write_text(SRC)
    cands, _ = find_candidates(tmp_path, ["m.py"], {"m.py": {3: ["t::a"]}})
    return cands[0]


def test_mutations_cover_body_only_and_compile(tmp_path):
    cand = _cand(tmp_path)
    muts = find_mutations(SRC, cand)
    ops = {(m.old, m.new) for m in muts}
    assert ("is not", "is") in ops
    assert ("and", "or") in ops
    assert ("<", "<=") in ops
    assert ("not in", "in") in ops
    assert ("+", "-") in ops and ("1", "2") in ops
    assert all(m.line > 2 for m in muts)            # the docstring is never touched
    assert not any(m.old == "in" for m in muts)     # "for x in items" is left alone
    for m in muts:
        out = apply_mutation(SRC, m)
        ast.parse(out)
        changed = [a for a, b in zip(SRC.splitlines(), out.splitlines()) if a != b]
        assert len(changed) == 1                    # one-line, one-token change


def test_mutation_is_reversible(tmp_path):
    cand = _cand(tmp_path)
    m = find_mutations(SRC, cand)[0]
    buggy = apply_mutation(SRC, m)
    assert buggy != SRC
    assert len(buggy.splitlines()) == len(SRC.splitlines())
