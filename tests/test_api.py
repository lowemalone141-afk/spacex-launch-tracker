import datetime as dt

import pytest

from launch_tracker.api import countdown, fetch, stats

SAMPLE = {"results": [
    {"name": "Falcon 9 Block 5 | Starlink Group 12-3", "net": "2026-12-06T10:00:00Z",
     "status": {"abbrev": "Go"}, "webcast_live": False,
     "rocket": {"configuration": {"name": "Falcon 9"}},
     "pad": {"name": "SLC-40", "location": {"name": "Cape Canaveral, FL, USA"}},
     "mission": {"description": "Starlink batch", "orbit": {"abbrev": "LEO"}}},
    {"name": "Starship | Flight 12", "net": "2026-12-10T12:30:00Z", "status": {"abbrev": "TBD"},
     "rocket": {"configuration": {"name": "Starship"}}, "pad": {"name": "OLP-1", "location": {"name": "Starbase, TX"}},
     "mission": None},
]}


def test_fetch_parses_and_builds_url():
    urls = []
    launches = fetch("upcoming", "SpaceX", 2, fetcher=lambda u: urls.append(u) or SAMPLE)
    assert "launch/upcoming/" in urls[0] and "search=SpaceX" in urls[0]
    assert launches[0].rocket == "Falcon 9" and launches[0].orbit == "LEO"
    assert launches[1].orbit == "?" and launches[1].net.tzinfo is not None


def test_fetch_bad_kind():
    with pytest.raises(ValueError):
        fetch("future", fetcher=lambda u: SAMPLE)


def test_countdown_formats():
    now = dt.datetime(2026, 12, 5, 12, 0, tzinfo=dt.timezone.utc)
    assert countdown(now + dt.timedelta(hours=1, minutes=2, seconds=3), now) == "T-01:02:03"
    assert countdown(now + dt.timedelta(days=2, hours=3), now) == "T-2d 03:00:00"
    assert countdown(now - dt.timedelta(seconds=30), now) == "T+00:00:30"


def test_stats():
    launches = fetch(fetcher=lambda u: SAMPLE)
    assert stats(launches) == {"Falcon 9": 1, "Starship": 1}
