# New opponent turn, step 2 v the simpler pricing - 288 games (2 Dec 2026)

Build 41837dc8 (branch claude/project-thread-dkte66). Both sides: the simpler pricing (136 rules off, both seats). Side A also plays the new
turn up to step 2 (charge now, plus his answer next turn in charge now and in hold or flee, plus the marker given up). Same 144 pairs,
seed 1, scenario mix and seat swaps as the planner 288 and step 1's 288. Static v static.

## Verdict

**Step 2 still beats the simpler pricing, +77 ±43 VP a game (1 SE), but it adds nothing measurable over step 1: game for game it is
-38 ±48 against step 1's +115 ±46, which is noise. 108 of the 288 games came out exactly as in step 1.**

| | A: new turn, step 2 | B: simpler pricing |
|---|---:|---:|
| VP margin A - B, a game | +77 ±43 | |
| Pairs better (both ways summed) | 72 | 68 (4 level) |
| Games won by margin | 149 | 139 |
| Plan time, median of game medians (s) | 1.1 | 1.0 |
| Slowest plan, median a game (s) | 2.1 | 2.1 |
| Slowest plan, 9 in 10 games under (s) | 3.2 | 3.0 |
| Slowest plan of the batch (s) | 6.8 | 6.3 |

Same games, A over the simpler pricing: planner +98 ±49 (14 s a plan); step 1 +115 ±46; step 2 +77 ±43.

## Check: real play
All 288 games ended in turn 6. Per game A / B: charges declared 4.7 / 4.5, unit moves 25.2 / 25.0, one plan a turn on each side.

## Counts (per game; whole batch in brackets)

| | A: step 2 | B: simple | Step 1's A | Step 1's B |
|---|---:|---:|---:|---:|
| Charges declared | 4.66 (1,342) | 4.47 (1,286) | 5.25 | 4.46 |
| Charges that made contact | 3.26 (939) | 3.11 (897) | 3.62 | 2.88 |
| Charges fell short (whole batch) | 135 | 104 | 167 | 103 |
| Charges by 300+ point units | 1.94 (559) | 1.89 (545) | 2.05 | 1.92 |
| **Units that set up twice running without charging** | 0.95 (275) | 1.22 (352) | 0.91 | 1.15 |
| **Picks priced above twice the unit's points** | 2.48 (714) | 2.51 (723) | 2.35 | 2.40 |
| CHARGE NOW JOB rows | 10.11 (2,912) | 0 | 9.95 | 0 |
| HIS ANSWER rows | 2.35 (678) | 0 | - | - |
| of them CHANGED the choice | 1.42 (408) | 0 | - | - |
| MARKER LEFT rows | 0.06 (17) | 0 | - | - |

Step 2 declares about one charge less every two games than step 1 (1,342 v 1,512 in the batch) and makes fewer contacts (939 v 1,043):
his answer talks it out of charges. Whether those were the charges that earned step 1's margin is not checked.

Counted as for step 1 (scripts/extra.py): set up twice = "close in to charge" picked two own turns running with no charge in either;
big picks = any job or move pick taken at a worth above twice the unit's points (the game-532 review's measure).

## Games
288 of 288 counted, all ended, none dropped.

## Not checked
- Which charges his answer dropped, and whether they were winners or losers in step 1 (the charge ledger of
  charges-earn-margin-2026-12-02 could be run on both batches).
- "How often a later job would have paid more than the one taken": job 2 is the only job so far, so it cannot be counted yet.
- Hold or flee answers on their own (rows written in the reaction are in the HIS ANSWER count, not split out).
- Sim findings (written with the replays).
