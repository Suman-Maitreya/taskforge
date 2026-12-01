"""A minimal Gemini client (standard library only) with an on-disk response cache.

LLM output is not deterministic, so every response is cached under a hash of
its prompt. Re-running the factory reuses the cache, which keeps the output
byte-identical and costs nothing. Commit the cache folder to share it.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_MODEL = "gemini-2.5-flash"
BASE = "https://generativelanguage.googleapis.com/v1beta"
API = BASE + "/models/{model}:generateContent"
_SKIP_WORDS = ("image", "tts", "audio", "live", "embedding", "vision", "learnlm", "gemma", "robotics")


def pick_model(names: list[str]) -> str | None:
    """Choose a sensible text model from the models a key can use: newest stable Flash first."""
    ranked = ranked_models(names)
    return ranked[0] if ranked else None


def ranked_models(names: list[str]) -> list[str]:
    """Usable text models, best first: Flash before Pro, full before lite, stable, newest."""
    def version(n: str) -> float:
        m = re.search(r"gemini-(\d+(?:\.\d+)?)", n)
        return float(m.group(1)) if m else 0.0
    usable = [n for n in names if n.startswith("gemini-") and not any(w in n for w in _SKIP_WORDS)]
    def rank(n: str):
        return ("flash" in n, "lite" not in n, "preview" not in n and "exp" not in n,
                version(n), n.endswith("latest"), -len(n))
    return sorted(usable, key=rank, reverse=True)
REPO_ROOT = Path(__file__).resolve().parent.parent


class LLMError(Exception):
    pass


def load_env(path: Path | None = None) -> None:
    """Read KEY=VALUE lines from .env into os.environ (existing variables win)."""
    path = path or REPO_ROOT / ".env"
    if not path.is_file():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        value = value.strip().strip('"').strip("'")
        if value:
            os.environ.setdefault(key.strip(), value)


class Gemini:
    def __init__(self, model: str | None = None, cache_dir: Path | None = None,
                 api_key: str | None = None, transport=None):
        load_env()
        self.model = model or os.environ.get("GEMINI_MODEL") or DEFAULT_MODEL
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY", "")
        self.cache_dir = (cache_dir or REPO_ROOT / "cache" / "gemini") / self.model
        self._transport = transport or self._http
        self.calls = 0
        self.cache_hits = 0
        self._ranked: list[str] = []
        self._tried = {self.model}
        self._fallbacks = 0
        self._last_call = 0.0
        self.min_interval = float(os.environ.get("GEMINI_MIN_INTERVAL", "6"))
        self._dead = ""

    def list_models(self) -> list[str]:
        """Models this key can call with generateContent."""
        if not self.api_key:
            raise LLMError("GEMINI_API_KEY is not set (put it in .env)")
        names, token = [], ""
        while True:
            url = BASE + "/models?pageSize=200" + (f"&pageToken={token}" if token else "")
            req = urllib.request.Request(url, headers={"x-goog-api-key": self.api_key})
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    data = json.loads(resp.read())
            except urllib.error.HTTPError as e:
                raise LLMError(f"Gemini HTTP {e.code}: {_short(e.read())}") from None
            except urllib.error.URLError as e:
                raise LLMError(f"cannot reach Gemini: {e.reason}") from None
            for m in data.get("models", []):
                if "generateContent" in m.get("supportedGenerationMethods", []):
                    names.append(m["name"].split("/", 1)[-1])
            token = data.get("nextPageToken", "")
            if not token:
                return sorted(names)

    def resolve_model(self) -> None:
        """Before the first call, make sure the configured model exists for this key.

        Retired models return 404, so switch to the best available one up front. Doing it
        here (not mid-run) keeps the cache keyed by the model that actually answers.
        """
        try:
            names = self.list_models()
        except LLMError as e:
            print(f"      Could not list Gemini models ({e}); trying {self.model!r} anyway.", flush=True)
            return
        self._ranked = ranked_models(names)
        if self.model in names:
            return
        if not self._ranked:
            raise LLMError("this key cannot use any Gemini text model")
        print(f"      Gemini model {self.model!r} is not available; using {self._ranked[0]!r}. "
              f"Set GEMINI_MODEL in .env to choose another.", flush=True)
        self._use(self._ranked[0])

    def _use(self, model: str) -> None:
        self.model = model
        self.cache_dir = self.cache_dir.parent / model
        self._tried.add(model)

    MAX_FALLBACKS = 2

    def _fallback(self, why: str) -> bool:
        """Switch to the next-best model when the current one keeps failing (at most twice a run)."""
        if self._fallbacks >= self.MAX_FALLBACKS:
            return False
        self._fallbacks += 1
        for m in self._ranked:
            if m not in self._tried:
                print(f"      Gemini {self.model!r} {why}; falling back to {m!r}.", flush=True)
                self._use(m)
                return True
        return False

    def _http(self, body: dict) -> dict:
        if not self.api_key:
            raise LLMError("GEMINI_API_KEY is not set (put it in .env)")
        # Google asks clients to back off on 429/503. GEMINI_BUSY_WAITS (seconds, comma separated)
        # makes a run more patient when the free tier is busy, e.g. "30,60,120,240".
        busy_waits = [float(x) for x in os.environ.get("GEMINI_BUSY_WAITS", "5,10,20").split(",") if x.strip()]
        attempt = 0
        while True:
            req = urllib.request.Request(
                API.format(model=self.model), data=json.dumps(body).encode(),
                headers={"Content-Type": "application/json", "x-goog-api-key": self.api_key},
            )
            try:
                with urllib.request.urlopen(req, timeout=120) as resp:
                    return json.loads(resp.read())
            except urllib.error.HTTPError as e:
                detail = _short(e.read())
                gen = body.get("generationConfig", {})
                if e.code == 400 and "thinking" in detail.lower() and "thinkingConfig" in gen:
                    gen.pop("thinkingConfig")  # some models reject it
                    continue
                if e.code == 404 and self._fallback("was not found"):
                    attempt = 0
                    continue
                if e.code in (429, 500, 503):
                    daily = e.code == 429 and "per day" in detail.lower().replace("perday", "per day")
                    if attempt < len(busy_waits) and not daily:  # a daily quota does not come back by waiting
                        time.sleep(busy_waits[attempt])
                        attempt += 1
                        continue
                    if self._fallback(f"is overloaded (HTTP {e.code}: {detail[:120]})"):
                        attempt = 0
                        continue
                    self._dead = (f"Gemini is overloaded (HTTP {e.code}: {detail[:120]}); using templates for the rest "
                                  "of this run. Re-run later: finished answers are cached.")
                    raise LLMError(self._dead) from None
                raise LLMError(f"Gemini HTTP {e.code}: {detail}") from None
            except (urllib.error.URLError, TimeoutError, OSError) as e:
                reason = getattr(e, "reason", None) or str(e) or type(e).__name__
                if attempt < len(busy_waits):
                    time.sleep(busy_waits[attempt])
                    attempt += 1
                    continue
                if self._fallback(f"timed out ({reason})"):
                    attempt = 0
                    continue
                self._dead = (f"Gemini keeps timing out ({reason}); using templates for the rest "
                              "of this run. Re-run later: finished answers are cached.")
                raise LLMError(self._dead) from None

    def generate(self, prompt: str, system: str = "", max_tokens: int = 2048,
                 json_mode: bool = False) -> str:
        if self._dead:
            raise LLMError(self._dead)
        try:
            return self._generate(prompt, system, max_tokens, json_mode)
        except LLMError as e:
            if "HTTP 4" in str(e) and "HTTP 429" not in str(e):
                self._dead = str(e)  # bad key or model: stop calling, use templates for the rest
            raise

    def _cache_path(self, prompt: str, system: str, settings: str = "", model: str | None = None) -> Path:
        # settings is empty for the defaults, so older cache entries stay valid
        model = model or self.model
        key = hashlib.sha256(f"{model}\n{system}\n{prompt}{settings}".encode()).hexdigest()[:24]
        return self.cache_dir.parent / model / f"{key}.json"

    def _cached_elsewhere(self, prompt: str, system: str, settings: str) -> Path | None:
        """A replay without a key: the recording run may have fallen back to another model
        part-way, so look for the answer under every model that has a cache directory."""
        if not self.cache_dir.parent.is_dir():
            return None
        for d in sorted(self.cache_dir.parent.iterdir()):
            if d.is_dir() and d.name != self.model:
                p = self._cache_path(prompt, system, settings, d.name)
                if p.is_file():
                    return p
        return None

    def _generate(self, prompt: str, system: str = "", max_tokens: int = 2048,
                  json_mode: bool = False) -> str:
        settings = "" if (max_tokens, json_mode) == (2048, False) else f"\n[{max_tokens},{json_mode}]"
        cached = self._cache_path(prompt, system, settings)
        if not cached.is_file() and not self.api_key:
            cached = self._cached_elsewhere(prompt, system, settings) or cached
        if cached.is_file():
            self.cache_hits += 1
            return json.loads(cached.read_text(encoding="utf-8"))["text"]
        body = {
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0, "maxOutputTokens": max_tokens,
                                 "thinkingConfig": {"thinkingBudget": 0}},
        }
        if json_mode:
            body["generationConfig"]["responseMimeType"] = "application/json"
        if system:
            body["systemInstruction"] = {"parts": [{"text": system}]}
        # Free-tier keys allow only a few requests per minute: space new calls out.
        wait = self.min_interval - (time.monotonic() - self._last_call)
        if wait > 0 and self._last_call:
            time.sleep(wait)
        self._last_call = time.monotonic()
        data = self._transport(body)
        self.calls += 1
        try:
            text = "".join(p.get("text", "") for p in data["candidates"][0]["content"]["parts"])
        except (KeyError, IndexError):
            raise LLMError(f"unexpected Gemini response: {json.dumps(data)[:300]}") from None
        cached = self._cache_path(prompt, system, settings)  # the model may have changed (fallback)
        cached.parent.mkdir(parents=True, exist_ok=True)
        cached.write_text(json.dumps({"model": self.model, "prompt_sha": cached.stem, "text": text},
                                     indent=1) + "\n", encoding="utf-8")
        return text


def _short(raw: bytes) -> str:
    """One-line summary of a Google API error body."""
    text = raw.decode(errors="replace")
    try:
        return json.loads(text)["error"]["message"].splitlines()[0][:200]
    except (ValueError, KeyError, TypeError, AttributeError):
        return " ".join(text.split())[:200]
