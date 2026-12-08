# Shot price (SHOTS SHARED BY POINTS) on v off: 288 games (build a16be737, 9 December 2026)

**Verdict: not worse. +11 ±40 VP a game for side A (shot price on), inside the noise** (285 games that ended, 141 pairs; pairs better/worse/same
59/57/25). All 96 rounds pass the check. 3 games did not end (below); none of them is on the side with the shot price on and new.

Build a16be737 (branch claude/project-thread-jn1klg, code only = main ed5f9f84 + sjvldn a5f5e464 (shortest way in) + 78m6bq 5646c93c (chargers move
together, Q165) + t4az1o 7dfe9fd3 (shot price); merged cleanly, built, 38 of 38 shot-price/price-parts/rules-off tests passed; full suite not run here).
Both sides play the new turn on simple pricing, main settings. Side A has SHOTS SHARED BY POINTS on, side B off (shots-shared-by-points@opponent
rounds 1-48, @mine rounds 49-96). 144 pairs of danger-h2h-2026-11-20, seed 1, scenario mix, both ways.

## Result

| VP a game | Side A (on) | Side B (off) | A - B |
| --- | ---: | ---: | ---: |
| Margin (pairs) | | | **+11 ±40** |
| Kills | 757 | 770 | -13 |
| Objectives | 612 | 589 | +23 |
| Leaders | 49 | 46 | +2 |

## The switch's own figures

| | Side A (on) | Side B (off) |
| --- | ---: | ---: |
| SHOTS SHARED BY POINTS rows | 3,931 (305 CHANGED, about 1 a game) | 0 |
| Charges declared / in contact | 1,595 / 1,141 | 1,604 / 1,197 |
| Hunts | 1,708 | 1,669 |
| NOT AS PRICED | 143 | 112 |

Example: "stays: shots there ~8.5 VP (Ironblaster 2 ~8.5 of ~39.4, shared with our other units ~143.8), in place of ~83.2 VP for being shot dead alone".

## Shots and magic: claimed against came (list moves, VP a game for one side)

| | Side A (shared by points) | Side B (shot dead alone) |
| --- | ---: | ---: |
| List-move rows (the move made) | 9,206 | 9,145 |
| Rows with a shot claim of 0.5 VP or more | 1,919 | 1,080 |
| **Shots claimed** | **101** | **146** |
| **Came** (shots, spells, war machines, breath at the unit before its next move) | **121** | **107** |
| Rows that took such wounds | 548 | 560 |

On the side with it on, the claim moves from over-claiming (146 claimed v 107 came) to slightly under (101 v 121), and twice as many moves
carry a claim. How "came" is read (scripts/shotclaims.py): the wounds the log's shooting, spell, war machine and breath lines put on the unit,
outside a fight, from its move to its side's next move, as a share of its starting models (one wound a model, capped at all of them), times the
unit's own points (characters not counted; 60 and 72 rows that took wounds found no points and count 0). Side B's claim is read off its risk
as the build's own script does. A rough count, not the build's four-game table: use it for the direction, not the exact figure.

## Standing counts

| | Side A (on) | Side B (off) |
| --- | ---: | ---: |
| Picks priced above twice the unit's points | 456 | 431 |
| Units set up twice running without charging | 234 | 230 |
| Thinking time per computer turn, median / 90th percentile | 8.87 s / 18.29 s | 8.68 s / 18.01 s |

## Games that did not end (3; last batch on c310f7d7: 0)

| Round | Pair | Stalled side | Cause | From |
| --- | --- | --- | --- | --- |
| 60 | L2531 | Opponent = side A (on), turn 5 Movement | "The computer could not go on" (sim bug S-fc1f59, known: 3 games in earlier batches, all before tonight's builds) | not the shot price's own bug (seen without it) |
| 67 | L1135 | Mine = side B (off), turn 1 Shooting | "Sky Lantern Crane Gun ... out of range of the target: they do not shoot" and the turn never ends (S-660e54, new) | not the shot price (its side had it off); new since the last batch: tonight's main or the two charge fixes, not traced |
| 90 | L1034 | Mine = side B (off), turn 4 Shooting | the same Sky Lantern stop (S-d9ce3b, new; same cause as S-660e54) | as above |

The Sky Lantern stop is a new bug worth its own thread: the computer picks a Crane Gun target out of range, the game refuses, and the
phase never ends.

## Running it

About 18 parts could not start at first (account session limit); the coordinator re-sent them and parts 45 and 47 played in the owner's
container with part 48. Several parts could not push to simulation-data: no effect, every game came from the round files on the mount.
Rounds 14 and 62 (part 14's "new turn mine/opponent" wording): the check finds new-turn rows from both sides in every game.

Files: merge-output.txt, check-rounds-output.txt, extra-output.txt, rows-output.txt, shotclaims-output.txt (scripts/shotclaims.py).

- **Replays:** branch claude/project-thread-jn1klg commit 299ba128f1 (sp-* folders, all 288 games, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch (commit in the INDEX.md row's history).
