# New opponent turn, step 1 v the simpler pricing - 288 games (2 Dec 2026)

Build e87f412c (branch claude/project-thread-dkte66, on main 81651e45). Both sides: the simpler pricing (the planner 288's side B list,
136 rules off, for both seats). Side A also plays step 1 of the new turn (OWWT_NEW_TURN: the charge-now job). Same 144 pairs, seed 1,
scenario mix and seat swaps as the planner 288 of 1 Dec. Static v static.

## Check first: is it real play? Yes.

All 288 games ended in turn 6. Per game, side A / side B, with the planner 288's simple side in brackets:

| | A: new turn | B: simple | (planner 288, simple side) |
|---|---:|---:|---:|
| Charges declared | 5.2 | 4.5 | (5.2) |
| Unit moves in the Movement phase | 25.3 | 24.5 | (25.7) |
| Plans (one a turn) | 6 | 6 | (6.5) |
| Plan seconds, median / slowest a game | 1.0 / 2.0 | 1.0 / 2.0 | (0.9 / 2.0) |

Games take 2.7 minutes (median) because both sides think about 1 s a turn.

## Verdict

**Step 1 wins: side A beats the simpler pricing by +115 ±46 VP a game (1 SE), about two and a half standard errors, at no extra thinking time.**

| | A: new turn | B: simpler pricing |
|---|---:|---:|
| VP margin A - B, a game | +115 ±46 | |
| Pairs better (both ways summed) | 89 | 51 (4 level) |
| Games won by margin | 152 | 136 |
| Plan time, median of game medians (s) | 1.0 | 1.0 |
| Slowest plan, median a game (s) | 2.0 | 2.0 |
| Slowest plan, 9 in 10 games under (s) | 3.1 | 3.0 |
| Slowest plan of the batch (s) | 7.2 | 9.4 |

For comparison, the planner and all on it against the same simpler pricing, same games (1 Dec): +98 ±49, at 14.1 s a plan.

## The counts asked for (per game, both sides)

| | A: new turn | B: simple | Planner 288: planner side | Planner 288: simple side |
|---|---:|---:|---:|---:|
| Charges declared | 5.25 | 4.46 | 3.76 | 5.17 |
| Charges that made contact | 3.62 | 2.88 | 2.75 | 3.55 |
| Charges fell short (whole batch) | 167 | 103 | 96 | 107 |
| Charges declared by 300+ point units | 2.05 (591) | 1.92 (553) | 1.56 | 2.11 |
| Units that set up twice running without charging | 0.91 (263) | 1.15 (330) | not counted (see below) | 1.13 |
| Picks priced above twice the unit's points | 2.35 (677) | 2.40 (691) | 6.02 | 2.57 |
| CHARGE NOW JOB rows | 9.95 | 0 | - | - |

How they were counted (scripts/extra.py):
- Set up twice running: a unit whose job pick is "close in to charge" in two turns in a row and that declares no charge in either,
  counted once per unit per game. The planner side words its picks differently, so it shows 0 there: not comparable.
- Big picks: every job or move pick whose taken worth is above twice the unit's own points, as in game-532-review big-figures.md
  (that script gives 6 and 2.6 on the planner 288; this one 6.02 and 2.57).

## Games
288 of 288 counted, all ended, none dropped. Round 87 stopped once and was resumed by its part.

## Not checked
- Which charges earn the margin (charge now picks against what the simple side would have done).
- Why side A's charges fall short more often (167 v 103).
- Plan time per turn (one plan a turn; per game figures in plan-times-per-game.tsv).
- Sim findings (written with the replays).
