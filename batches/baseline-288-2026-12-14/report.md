# Baseline: today's computer v the 2 December pricing, 288 games (main 521a0b21, 14 December 2026)

**Verdict: today's computer is ahead, but inside the noise: +38 ±52 VP a game** (286 games, 142 pairs; games won by margin 149 v 137,
pairs better/worse 75/67). Today's computer makes Morten's noted move in **42 of 99** notes against **34 of 99** (notes-check.md), and
thinks about **2 seconds more a turn** (median 11.1 s v 9.2 s). 2 games crash on main (below).

Side A = today's computer as the test site plays it (new turn, simple pricing). Side B = the same with the 29 computer switches added since
2 December switched off (switched-off-on-side-B.txt; Morten Q371 "1", Q372 "1" for the three move-made-as-priced fixes). Every game-rule and
engine fix is the same for both sides, and so is every price fix built without a switch (volley shooter count, stone thrower estimate,
cannonball bounce, duel fixes, gun mask). 144 pairs of danger-h2h-2026-11-20, seed 1, scenario mix, both ways.

## Result

| VP a game | Today | 2 December pricing | Today - 2 Dec |
| --- | ---: | ---: | ---: |
| Margin (pairs) | | | **+38 ±52** |
| Kills | 723 | 702 | +21 |
| Objectives | 576 | 560 | +16 |
| Leaders | 37 | 38 | -1 |

| | Today | 2 December pricing |
| --- | ---: | ---: |
| Charges declared / in contact | 1,579 / 1,119 | 1,444 / 1,033 |
| Hunts | 1,489 | 2,144 |
| NOT AS PRICED (move not made as priced) | **27** | **721** |
| Thinking time per computer turn, median / 90th percentile | 11.1 s / 22.3 s | 9.2 s / 18.8 s |
| Picks priced above twice the unit's points | 532 | 567 |
| Units set up twice running without charging | 277 | 317 |

## Shots and magic, claimed against came (list moves, VP a game for one side; rough count, scripts/shotclaims.py)

| | Today | 2 December pricing |
| --- | ---: | ---: |
| Claimed | 118 | 146 |
| Came | 125 | 97 |

## His noted moves (notes-check.md)

| | Today | 2 December pricing |
| --- | ---: | ---: |
| He named another move: computer now makes his | 5 of 41 | 3 of 41 |
| He agreed: computer still makes that move | 37 of 58 | 31 of 58 |
| **All** | **42 of 99** | **34 of 99** |

## Crashes on main (2 games left out; bug for a thread)

Both are a stack overflow in the command-range check called from the Phalanx formation check (StatusEffectService.QueryCommandRangeAsync /
GetCommandRangeAsync, looping through command range, rank bonus and Phalanx), on main 521a0b21, same on both sides' settings and reproduced here:
- Round 8, pair L1319 (Mine = today): logs in crash-L1319-r8/.
- Round 70, pair L1927 (Opponent = today): logs in crash-L1927-r70/ (crashed 3 times, also in the owner's container).
No other game stalled.

## Running it

About 15 parts could not start at first (account session limit) and were sent their start message again; parts 45 to 48 played in the owner's
container. Every round's rules-off list was checked: the same 128 shared rule tags for both sides plus the 29 for side B only (part 34's "93"
counted the names before they expand). Go 18:45 UTC, last round 19:40 UTC.

Files: merge-output.txt, extra-output.txt, rows-output.txt, shotclaims-output.txt, notes-check.md (+ notes-today/, notes-dec2/).

- **Replays:** branch claude/project-thread-jn1klg commit b59e639bac (bl-* folders, all 286 games, now the batch on the site list; on the replay page after the next push to main).
