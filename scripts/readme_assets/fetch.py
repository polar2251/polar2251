"""Network access: cached downloads, MIME sniffing, and GitHub API helpers."""

from __future__ import annotations

import json
import os
import urllib.request
from pathlib import Path

from . import CACHE

_UA = "polar2251-readme"


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": _UA, "Accept": "application/json, */*"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def cached(url: str, name: str) -> Path:
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if not path.exists():
        path.write_bytes(fetch(url))
    return path


def detect_image_mime(data: bytes) -> str:
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        return "image/png"
    if data.startswith(b"\xff\xd8\xff"):
        return "image/jpeg"
    if data.startswith(b"RIFF") and data[8:12] == b"WEBP":
        return "image/webp"
    return "image/png"


def gh_json(url: str):
    headers = {"User-Agent": _UA, "Accept": "application/vnd.github+json"}
    if token := os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = f"Bearer {token}"
    with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
        return json.load(r)


def github_stars(user: str) -> tuple[int, int, dict[str, int]]:
    """Total stars and public repo count for `user`, plus stars per repo (forks excluded)."""
    repos: list[dict] = []
    page = 1
    while True:
        chunk = gh_json(f"https://api.github.com/users/{user}/repos?per_page=100&page={page}")
        repos += chunk
        if len(chunk) < 100:
            break
        page += 1
    own = [r for r in repos if not r["fork"]]
    per_repo = {r["full_name"]: r["stargazers_count"] for r in own}
    return sum(per_repo.values()), len(own), per_repo
