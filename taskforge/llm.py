"""A minimal Gemini client (standard library only) with an on-disk response cache.

LLM output is not deterministic, so every response is cached under a hash of
its prompt. Re-running the factory reuses the cache, which keeps the output
byte-identical and costs nothing. Commit the cache folder to share it.
"""
from __future__ import annotations

import hashlib
import json
import os
import time
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_MODEL = "gemini-2.5-flash"
API = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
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

    def _http(self, body: dict) -> dict:
        if not self.api_key:
            raise LLMError("GEMINI_API_KEY is not set (put it in .env)")
        req = urllib.request.Request(
            API.format(model=self.model), data=json.dumps(body).encode(),
            headers={"Content-Type": "application/json", "x-goog-api-key": self.api_key},
        )
        for attempt in range(4):
            try:
                with urllib.request.urlopen(req, timeout=90) as resp:
                    return json.loads(resp.read())
            except urllib.error.HTTPError as e:
                detail = e.read().decode(errors="replace")[:300]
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
