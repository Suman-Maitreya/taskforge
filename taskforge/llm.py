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
    def version(n: str) -> float:
        m = re.search(r"gemini-(\d+(?:\.\d+)?)", n)
        return float(m.group(1)) if m else 0.0
    usable = [n for n in names if n.startswith("gemini-") and not any(w in n for w in _SKIP_WORDS)]
    if not usable:
        return None
    def rank(n: str):
        return ("flash" in n, "lite" not in n, "preview" not in n and "exp" not in n,
                version(n), n.endswith("latest"), -len(n))
    return max(usable, key=rank)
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
        self._switched = False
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

    def _switch_model(self, why: str) -> bool:
        """After a 404, move to a model the key can actually use. Returns True if switched."""
        if self._switched:
            return False
        self._switched = True
        choice = pick_model(self.list_models())
        if not choice or choice == self.model:
            return False
        print(f"      Gemini model {self.model!r} is not available ({why}); using {choice!r}. "
              f"Set GEMINI_MODEL in .env to choose another.", flush=True)
        self.model = choice
        self.cache_dir = self.cache_dir.parent / choice
        return True

    def _http(self, body: dict) -> dict:
        if not self.api_key:
            raise LLMError("GEMINI_API_KEY is not set (put it in .env)")
        for attempt in range(5):
            req = urllib.request.Request(
                API.format(model=self.model), data=json.dumps(body).encode(),
                headers={"Content-Type": "application/json", "x-goog-api-key": self.api_key},
            )
            try:
                with urllib.request.urlopen(req, timeout=90) as resp:
                    return json.loads(resp.read())
            except urllib.error.HTTPError as e:
                detail = _short(e.read())
                if e.code == 404 and self._switch_model("not found"):
                    continue
                if e.code == 400 and "thinking" in detail.lower() and "thinkingConfig" in body.get("generationConfig", {}):
                    body["generationConfig"].pop("thinkingConfig")  # older or newer models may reject it
                    continue
                if e.code in (429, 500, 503) and attempt < 3:
                    time.sleep(5 * (attempt + 1))  # free tier rate limit: back off and retry
                    continue
                raise LLMError(f"Gemini HTTP {e.code}: {detail}") from None
            except urllib.error.URLError as e:
                if attempt < 3:
                    time.sleep(3)
                    continue
                raise LLMError(f"cannot reach Gemini: {e.reason}") from None
        raise LLMError("Gemini: retries exhausted")

    def generate(self, prompt: str, system: str = "") -> str:
        if self._dead:
            raise LLMError(self._dead)
        try:
            return self._generate(prompt, system)
        except LLMError as e:
            if "HTTP 4" in str(e) and "HTTP 429" not in str(e):
                self._dead = str(e)  # bad key or model: stop calling, use templates for the rest
            raise

    def _generate(self, prompt: str, system: str = "") -> str:
        key = hashlib.sha256(f"{self.model}\n{system}\n{prompt}".encode()).hexdigest()[:24]
        cached = self.cache_dir / f"{key}.json"
        if cached.is_file():
            self.cache_hits += 1
            return json.loads(cached.read_text(encoding="utf-8"))["text"]
        body = {
            "contents": [{"role": "user", "parts": [{"text": prompt}]}],
            "generationConfig": {"temperature": 0, "maxOutputTokens": 2048,
                                 "thinkingConfig": {"thinkingBudget": 0}},
        }
        if system:
            body["systemInstruction"] = {"parts": [{"text": system}]}
        data = self._transport(body)
        self.calls += 1
        try:
            text = "".join(p.get("text", "") for p in data["candidates"][0]["content"]["parts"])
        except (KeyError, IndexError):
            raise LLMError(f"unexpected Gemini response: {json.dumps(data)[:300]}") from None
        cached.parent.mkdir(parents=True, exist_ok=True)
        cached.write_text(json.dumps({"model": self.model, "prompt_sha": key, "text": text},
                                     indent=1) + "\n", encoding="utf-8")
        return text


def _short(raw: bytes) -> str:
    """One-line summary of a Google API error body."""
    text = raw.decode(errors="replace")
    try:
        return json.loads(text)["error"]["message"].splitlines()[0][:200]
    except (ValueError, KeyError, TypeError, AttributeError):
        return " ".join(text.split())[:200]
