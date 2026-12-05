"""Fetch upcoming and past launches from the public Launch Library 2 API (thespacedevs.com)."""
from __future__ import annotations

import datetime as dt
import json
import os
import urllib.parse
import urllib.request
from dataclasses import dataclass

BASE = os.environ.get("LL2_BASE_URL", "https://ll.thespacedevs.com/2.2.0")


@dataclass
class Launch:
    name: str
    net: dt.datetime
    status: str
    rocket: str
    pad: str
    location: str
    orbit: str
    mission: str
    webcast_live: bool = False

    @classmethod
    def from_api(cls, d: dict) -> "Launch":
        mission = d.get("mission") or {}
        pad = d.get("pad") or {}
        return cls(
            name=d.get("name", "?"),
            net=dt.datetime.fromisoformat(d["net"].replace("Z", "+00:00")),
            status=(d.get("status") or {}).get("abbrev", "?"),
            rocket=((d.get("rocket") or {}).get("configuration") or {}).get("name", "?"),
            pad=pad.get("name", "?"),
            location=(pad.get("location") or {}).get("name", "?"),
            orbit=(mission.get("orbit") or {}).get("abbrev", "?") if mission else "?",
            mission=(mission.get("description") or "")[:300],
            webcast_live=bool(d.get("webcast_live")),
        )


def _get(url: str) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": "spacex-launch-tracker/0.1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def fetch(kind: str = "upcoming", search: str = "SpaceX", limit: int = 10, fetcher=_get) -> list[Launch]:
    if kind not in {"upcoming", "previous"}:
        raise ValueError("kind must be 'upcoming' or 'previous'")
    q = urllib.parse.urlencode({"search": search, "limit": limit, "mode": "normal"})
    data = fetcher(f"{BASE}/launch/{kind}/?{q}")
    return [Launch.from_api(d) for d in data.get("results", [])]


def countdown(target: dt.datetime, now: dt.datetime | None = None) -> str:
    now = now or dt.datetime.now(dt.timezone.utc)
    secs = int((target - now).total_seconds())
    sign = "T-" if secs >= 0 else "T+"
    secs = abs(secs)
    d, rem = divmod(secs, 86400)
    h, rem = divmod(rem, 3600)
    m, s = divmod(rem, 60)
    return f"{sign}{d}d {h:02d}:{m:02d}:{s:02d}" if d else f"{sign}{h:02d}:{m:02d}:{s:02d}"


def stats(launches: list[Launch]) -> dict[str, int]:
    out: dict[str, int] = {}
    for l in launches:
        out[l.rocket] = out.get(l.rocket, 0) + 1
    return dict(sorted(out.items(), key=lambda kv: -kv[1]))
