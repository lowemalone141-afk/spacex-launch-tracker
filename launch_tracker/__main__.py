"""CLI:
  python -m launch_tracker                     # next SpaceX launches with countdowns
  python -m launch_tracker --past --limit 20   # recent launches + rocket stats
  python -m launch_tracker --search Starship --brief   # Grok writes a short briefing
  python -m launch_tracker --tz -6            # show times in US Central (CST)
"""
from __future__ import annotations

import argparse
import datetime as dt
import sys

from .api import countdown, fetch, stats
from .grok import GrokClient, GrokError


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="spacex-launch-tracker")
    p.add_argument("--search", default="SpaceX")
    p.add_argument("--limit", type=int, default=8)
    p.add_argument("--past", action="store_true")
    p.add_argument("--tz", type=float, default=0.0, help="UTC offset in hours for display")
    p.add_argument("--brief", action="store_true", help="ask Grok for a short briefing")
    a = p.parse_args(argv)
    tz = dt.timezone(dt.timedelta(hours=a.tz))
    launches = fetch("previous" if a.past else "upcoming", a.search, a.limit)
    if not launches:
        print("No launches found."); return 0
    for l in launches:
        live = " 🔴 LIVE" if l.webcast_live else ""
        print(f"{l.net.astimezone(tz):%Y-%m-%d %H:%M} {countdown(l.net):>16}  [{l.status:<4}] {l.name}{live}")
        print(f"{'':18}{l.rocket} · {l.pad}, {l.location} · orbit {l.orbit}")
    if a.past:
        print("\nBy rocket:", ", ".join(f"{k}: {v}" for k, v in stats(launches).items()))
    if a.brief:
        text = "\n".join(f"- {l.name} at {l.net.isoformat()} ({l.status}), {l.orbit}: {l.mission}" for l in launches)
        try:
            print("\n" + GrokClient().ask("Write a short, exciting but factual launch briefing (max 120 words) "
                                          f"from these launches only:\n{text}"))
        except GrokError as e:
            print(f"(briefing unavailable: {e})", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
