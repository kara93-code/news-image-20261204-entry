# news-image-20261204 — "The World in One Day"

[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/kara93-code/news-image-20261204-entry/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/kara93-code/news-image-20261204-entry/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

Entry for the [make.fun news-image-20261204 bounty](https://make.fun/bounty/news-image-20261204).

One image summing up world news of **Friday 4 December 2026**. Built for the
make.fun contest `news-image-20261204` (free, $100 pool, deadline 6 Dec 07:00 WIB).

## What it is

A morning front page: masthead + ticker, one-line stat strip, a lead story
with a drawn route panel, three mid stories, last night's football reported
this morning, a schematic world map with 12 numbered pins + legend, an
8-item story grid, and a DATE CHECK strip naming yesterday's big stories
with their true dates so they are never mistaken for 4 Dec news.

- 15 stories, 12 places pinned, 8 fields (diplomacy, economy, sport,
  conflict, justice, energy, politics, society).
- 1024x1024 PNG, 165,202 bytes (under the 1 MiB limit).
- Drawn by code (Pillow, `draw.py`, dev only). No photos, no copied art.
- Entrypoint `main.py` is stdlib-only: it reads `assets/entry.png`,
  validates PNG magic + IHDR + IEND + size, and writes it to
  `$MAKEFUN_OUTPUT_DIR/entry.png` with mode 0644. No network, deterministic.

## Run

```
python3 draw.py            # render assets/entry.png (dev only, needs Pillow)
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

Two runs of `main.py` produce byte-identical output.

## DATE AUDIT — every story, its source, its date

Morning build: the day had only just started, so this submit uses only what
was verified as 4 December by 09:30 WIB. A resubmit with the full day
(RBI outcome, Chess Game 9 result, evening football) follows if verified better.

| # | Story | Source | Date | Label |
|---|-------|--------|------|-------|
| 1 | Kim returns home at dawn after first state visit to China; Xi summit 1 Dec, Tianjin tour 2-3 Dec; ties to a "new higher stage" | KCNA via Reuters / Korea JoongAng Daily | event + first report 4 Dec | OFFICIAL |
| 2 | RBI decides today, 10:00 IST; 31/40 economists expect +25bp to 5.75%, some +50bp; inflation above 6% band; rupee ~92.74/USD | The Hindu BusinessLine / FXStreet | decision 4 Dec (outcome not yet known at build) | EXPECTED |
| 3 | Chess Game 9 tonight, 19:30 IST Geneva; Sindarov leads Gukesh 5-3, needs 2.5 pts to 7.5 | Chess.com / Lichess | game 4 Dec | SCHEDULED |
| 4 | Torrential rain submerges Gaza displacement tents, damages buildings | morning wires, 4 Dec | reported 4 Dec | REPORT |
| 5 | Newcastle 2-1 Man Utd (Barnes brace) | 4 Dec daily briefing | played 3 Dec night, reported 4 Dec | REPORT |
| 6 | Barcelona 2-1 Atletico; Barca six clear of Real Madrid (4-0 vs Real Sociedad) | 4 Dec daily briefing | played 3 Dec night, reported 4 Dec | REPORT |
| 7 | Man City win; Haaland reaches a new mark; Arsenal lead cut | jagranjosh 4 Dec headlines | played 3 Dec night, reported 4 Dec | REPORT |
| 8 | Hakimi and Chawinga named Africa's 2026 Players of the Year | 4 Dec daily briefing | reported 4 Dec | REPORT |
| 9 | Protests grow over Modi's delimitation bills; detentions reported | morning wires, 4 Dec | reported 4 Dec | REPORT |
| 10 | Taliban deny removing Afghan women's names from health documents | morning wires, 4 Dec | reported 4 Dec | REPORT |
| 11 | US budget clock: funding runs out 11 Dec; Democrats press Iran war-powers limits | 4 Dec briefing | reported 4 Dec | REPORT |
| 12 | Iran vows to break the US naval blockade on Hormuz oil exports | 4 Dec briefing | reported 4 Dec | REPORT |
| 13 | Duterte trial Day 4 at The Hague; Maria Ressa testifies | 4 Dec briefing | reported 4 Dec | REPORT |
| 14 | Trump and Xi set to meet at the G20, 14-15 Dec, ahead of January trade-truce expiry | 4 Dec briefing | reported 4 Dec | REPORT |
| 15 | Moscow claims 900+ Ukrainian drones downed | 4 Dec briefing | reported 4 Dec | CLAIM |

Map pins: 1 Pyongyang, 2 Beijing, 3 Tianjin, 4 New Delhi, 5 Geneva, 6 Gaza,
7 Manchester, 8 Barcelona, 9 The Hague, 10 Kabul, 11 Washington, 12 Hormuz.

## DATE CHECK — excluded, with true dates (also printed on the image)

Rajya Sabha passes bills 177-65 (3 Dec) — Huang grilled by US Senate (3 Dec)
— Kyiv mall strike, 4 dead (3 Dec) — Carney drops 2030 climate target (3 Dec)
— Turkey quake 5.5, Corum (3 Dec) — Nepal flood toll 5,366 declared (3 Dec)
— CAT 2026 answer key (3 Dec) — Nobel Peace Prize chair ousted (2 Dec)
— China humanoid-robot romance rules, MIIT draft (2 Dec) — WMO El Nino
warning, strongest on record (3 Dec) — Ethiopia backs Abiy for president
(3 Dec) — Israel: six MPs break with Bennett, talk to Eisenkot (3 Dec)
— Syria navy chief killed in Saudi (3 Dec) — Warren Buffett dies (1 Dec)
— Michael Caine dies (1 Dec).

## Checks

- File: PNG magic bytes, IHDR 1024x1024, 165,202 bytes, IEND present.
- `main.py` twice, byte-identical, mode 0644.
- `makefun check` local: see submission notes in `~/workspace/makefun/news-image-20261204/`.
