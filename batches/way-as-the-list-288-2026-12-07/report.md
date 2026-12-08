# Way as the list on v off: 288 games (build c310f7d7, 8 December 2026)

**Verdict: not worse. +2 ±30 VP a game for side A (way as the list on), inside the noise.** All 96 rounds pass the check, all 288 games ended,
every game is in the round files (none replayed, despite failed pushes to simulation-data in several parts).

Both sides play the new turn on simple pricing, main settings (main 29609602 plus this branch). Side A has WAY AS THE LIST on, side B off
(way-as-the-list@opponent rounds 1-48, @mine rounds 49-96). 144 pairs of danger-h2h-2026-11-20, seed 1, scenario mix, both ways.

## Result

| | Side A (on) | Side B (off) | A - B a game |
| --- | ---: | ---: | ---: |
| VP a game (pairs) | | | **+2 ±30** (150 games won by margin, 138 lost; pairs better/worse/same 42/38/64) |
| Kills VP a game | 729 | 725 | +4 |
| Objectives VP a game | 591 | 589 | +2 |
| Leaders VP a game | 41 | 45 | -4 |

## The switch's own figures

| | Side A (on) | Side B (off) |
| --- | ---: | ---: |
| WAY AS THE LIST rows (unit charges thanks to it) | 84 (0.29 a game), all CHANGED | 0 |
| WAY AS THE LIST lines in the charge candidates | 513 (1.78 a game) | 0 |
| "no charge in its list that its figures can price" | **365 (1.27 a game)** | **528 (1.83 a game)** |
| Charges declared | 1,521 | 1,484 |
| Charges that made contact | 1,095 | 1,093 |
| Charges that fell short | 131 | 107 |

- The "no charge it can price" line drops by 31% on side A (1.83 to 1.27 a game per side). Both sides together it stood 3.1 a game here (3.8 on d0899638,
  another build). The build report expected about 3 in 4 of these lines to be this bug; the batch shows about 1 in 3 removed, so about 1.3 a game
  per side remain from other causes (not looked into).
- The extra charges did not turn into contact: 37 more declared, 2 more in contact, 24 more fell short.
- Example row: "Infernal Ironsworns reaches River Trolls past Infernal Castellan (General), as the Declare Charges list lets it | CHANGED: +41.6 VP v
  +0.0 VP instead of no charge (no route in its figures)".

## Standing counts

| | Side A (on) | Side B (off) |
| --- | ---: | ---: |
| Picks priced above twice the unit's points | 458 | 446 |
| Units set up twice running without charging | 227 | 231 |
| NOT AS PRICED | 108 | 125 |
| Thinking time per computer turn, median / 90th percentile | 8.01 s / 16.78 s | 8.06 s / 17.02 s |

No game stalled. Rounds 14 and 62 (part 14's wording "new turn mine/opponent"): the check confirms new-turn rows from both sides in every game.

## Running it

Most part threads' runs died twice (their turns ended with the run in the background); after a second nudge with a foreground wait all parts
finished. Parts 46, 47 and 48 played in the owner's container. Go 00:16 UTC, last round 01:58 UTC.

Files: merge-output.txt, check-rounds-output.txt, extra-output.txt, waylist-output.txt (scripts/waylist.py), rows-output.txt.

- **Replays:** branch claude/project-thread-jn1klg commit aca9e8bda6 (wl-* folders, all 288 games, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch, commit 6a04e39.
