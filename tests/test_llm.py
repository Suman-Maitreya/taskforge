import json

from taskforge.candidates import find_candidates
from taskforge.llm import Gemini, LLMError
from taskforge.requirement import check_leak, leak_score, llm_requirement

from test_core import TOY  # noqa: E402

GOOD = ("## Summary\nAdds two numbers, never returning a negative result.\n\n"
        "## Required behaviour\n- Returns the sum of both inputs.\n\n"
        "## Edge cases\n- If the sum is below zero, return zero.")
LEAKY = "## Summary\nDo this: total = a + b then if total < 0: total = 0 and return total."


def fake(text):
    calls = []

    def transport(body):
        calls.append(body)
        return {"candidates": [{"content": {"parts": [{"text": text}]}}]}
    return transport, calls


def _add(tmp_path):
    (tmp_path / "pkg").mkdir()
    (tmp_path / "pkg" / "toy.py").write_text(TOY)
    cands, _ = find_candidates(tmp_path, ["pkg/toy.py"], {"pkg/toy.py": {3: ["tests/t.py::test_add"]}})
    return next(c for c in cands if c.qualname == "add")


def test_cache_makes_reruns_free_and_identical(tmp_path):
    transport, calls = fake(GOOD)
    g = Gemini(model="m", cache_dir=tmp_path, api_key="k", transport=transport)
    assert g.generate("p") == GOOD
    assert g.generate("p") == GOOD
    assert len(calls) == 1 and g.cache_hits == 1
    saved = json.loads(next((tmp_path / "m").glob("*.json")).read_text())
    assert saved["text"] == GOOD


def test_good_requirement_is_used(tmp_path):
    cand = _add(tmp_path)
    transport, _ = fake(GOOD)
    g = Gemini(model="m", cache_dir=tmp_path / "c", api_key="k", transport=transport)
    req, info = llm_requirement(g, cand, TOY, tmp_path, "toy", "1.0", ["tests/t.py::test_add"], 5, True, "easy")
    assert info["requirement_source"] == "llm:m" and info["leak_check"] == "passed"
    assert "never returning a negative" in req
    assert "`tests/t.py::test_add`" in req and "All other 5 tests" in req


def test_leaky_requirement_falls_back_to_template(tmp_path):
    cand = _add(tmp_path)
    transport, _ = fake(LEAKY)
    g = Gemini(model="m", cache_dir=tmp_path / "c", api_key="k", transport=transport)
    req, info = llm_requirement(g, cand, TOY, tmp_path, "toy", "1.0", ["tests/t.py::test_add"], 5, True, "easy")
    assert info["requirement_source"] == "template"
    assert info["leak_check"].startswith("rejected")


def test_llm_failure_falls_back_to_template(tmp_path):
    cand = _add(tmp_path)

    def broken(body):
        raise LLMError("quota")
    g = Gemini(model="m", cache_dir=tmp_path / "c", api_key="k", transport=broken)
    req, info = llm_requirement(g, cand, TOY, tmp_path, "toy", "1.0", ["tests/t.py::test_add"], 5, True, "easy")
    assert info["requirement_source"] == "template" and "quota" in info["llm_error"]
    assert req.startswith("# Implement `add`")


def test_leak_checks():
    body = "    total = a + b\n    if total < 0:\n        total = 0\n    return total\n"
    assert check_leak("```python\nx\n```", body) == "contains a code block"
    assert check_leak(GOOD, body) is None
    assert leak_score(LEAKY, body) > 0.15


def test_pick_model_prefers_newest_stable_flash():
    from taskforge.llm import pick_model
    names = ["gemini-2.0-flash", "gemini-3.0-flash", "gemini-3.0-flash-lite", "gemini-3.1-pro-preview",
             "gemini-3.0-flash-image", "gemma-3-27b", "text-embedding-004"]
    assert pick_model(names) == "gemini-3.0-flash"
    assert pick_model(["gemini-2.5-pro"]) == "gemini-2.5-pro"
    assert pick_model(["gemma-3-27b"]) is None


def test_hard_errors_stop_further_calls(tmp_path):
    calls = []

    def denied(body):
        calls.append(1)
        raise LLMError("Gemini HTTP 403: API key not valid")
    g = Gemini(model="m", cache_dir=tmp_path, api_key="k", transport=denied)
    for prompt in ("a", "b", "c"):
        try:
            g.generate(prompt)
        except LLMError:
            pass
    assert len(calls) == 1


def test_overloaded_model_falls_back_to_next(monkeypatch, tmp_path):
    import io
    import urllib.error
    import taskforge.llm as L

    seen = []

    class Resp(io.BytesIO):
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    def fake_urlopen(req, timeout=0):
        seen.append(req.full_url)
        if "busy-model" in req.full_url:
            raise urllib.error.HTTPError(req.full_url, 503, "busy", {}, io.BytesIO(b'{"error":{"message":"high demand"}}'))
        return Resp(json.dumps({"candidates": [{"content": {"parts": [{"text": "ok"}]}}]}).encode())

    monkeypatch.setattr(L.urllib.request, "urlopen", fake_urlopen)
    monkeypatch.setattr(L.time, "sleep", lambda s: None)
    g = Gemini(model="busy-model", cache_dir=tmp_path, api_key="k")
    g._ranked = ["busy-model", "gemini-9-flash"]
    assert g.generate("p") == "ok"
    assert g.model == "gemini-9-flash"
    assert sum("busy-model" in u for u in seen) == 4  # 1 try + 3 backoff retries
    assert (tmp_path / "gemini-9-flash").is_dir()


def test_overload_everywhere_gives_up_after_two_fallbacks(monkeypatch, tmp_path):
    import io
    import urllib.error
    import taskforge.llm as L
    seen = []

    def busy(req, timeout=0):
        seen.append(req.full_url)
        raise urllib.error.HTTPError(req.full_url, 503, "busy", {}, io.BytesIO(b"{}"))

    monkeypatch.setattr(L.urllib.request, "urlopen", busy)
    monkeypatch.setattr(L.time, "sleep", lambda s: None)
    g = Gemini(model="a", cache_dir=tmp_path, api_key="k")
    g._ranked = ["a", "b", "c", "d", "e"]
    for p in ("x", "y"):
        try:
            g.generate(p)
        except LLMError:
            pass
    assert len(seen) == 3 * 4  # three models, 4 tries each, then stop for the run
    assert "overloaded" in g._dead


def test_replay_finds_answers_recorded_after_a_fallback(tmp_path, monkeypatch):
    monkeypatch.setattr("taskforge.llm.load_env", lambda *a, **k: None)  # .env would put the key back
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)  # replay must not reach the real API
    rec = Gemini(model="b", cache_dir=tmp_path, api_key="k", transport=lambda body: {
        "candidates": [{"content": {"parts": [{"text": "from b"}]}}]})
    rec.min_interval = 0
    assert rec.generate("p", json_mode=True, max_tokens=4096) == "from b"
    replay = Gemini(model="a", cache_dir=tmp_path, api_key="")
    assert replay.generate("p", json_mode=True, max_tokens=4096) == "from b"
    assert replay.cache_hits == 1
