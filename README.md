# spacex-launch-tracker

Follow every **SpaceX launch** from your terminal: upcoming launches with live countdowns, recent launch history with per-rocket stats, and an optional Grok-written launch briefing.

Data comes from the free, public [Launch Library 2 API](https://thespacedevs.com/llapi) by The Space Devs. No API key is needed for the tracker itself.

## Features

- Upcoming launches with `T-` countdowns and launch status (Go / TBD / TBC / Hold)
- Rocket, pad, location and target orbit for every launch
- `--past` history with per-rocket counts
- `--search Starship` (or `Falcon Heavy`, `Starlink`, `Crew`…)
- `--tz -5` (ET), `--tz -6` (CT), `--tz -8` (PT) to show times in your timezone
- `--brief`: a short launch briefing written by Grok from the real data
- 🔴 LIVE marker when the webcast is live

## Quick start

```bash
git clone https://github.com/lowemalone141-afk/spacex-launch-tracker
cd spacex-launch-tracker
python -m launch_tracker --tz -5          # US Eastern
python -m launch_tracker --search Starship
python -m launch_tracker --past --limit 20
XAI_API_KEY=your-key python -m launch_tracker --brief
```

## Example output

```text
2026-12-05 14:48       T-01:42:10  [Go  ] Falcon 9 Block 5 | NROL-132
                  Falcon 9 · Space Launch Complex 4E, Vandenberg SFB, CA, USA · orbit LEO
```

Note: the free Launch Library 2 tier is rate-limited (about 15 requests/hour), which is plenty for personal use.

## Configuration

| Variable | Default | Description |
|---|---|---|
| `XAI_API_KEY` | – | Your xAI API key from https://console.x.ai (required for Grok features) |
| `GROK_MODEL` | `grok-4` | Grok model to use |
| `XAI_BASE_URL` | `https://api.x.ai/v1` | API base URL |
| `LL2_BASE_URL` | `https://ll.thespacedevs.com/2.2.0` | Launch Library 2 base URL (use `lldev.thespacedevs.com` for testing) |

## Tests

```bash
pip install -r requirements.txt
pytest
```

All network/API calls are mocked in the tests, so no API key is needed.

## Roadmap

- [ ] Desktop notification 10 minutes before liftoff
- [ ] Export upcoming launches to an `.ics` calendar
- [ ] Landing/booster reuse statistics

## License

MIT © 2026 Lowe Malone
