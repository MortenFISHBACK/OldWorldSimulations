# Planner on v simpler pricing - 288 games (1 Dec 2026)

Build main 81651e45f. Side A: the computer as simulations play it today (planner and everything on it on). Side B: the simpler pricing
(132 switches off: the planner, worked-out chances, standing still by numbers, and everything that only acts while the planner is on).
The 144 pairs of the 20/22 Nov baselines, seed 1, scenario mix, both ways. Static v static.

**Verdict: the planner side wins by +98 ±49 VP a game (1 SE), about two standard errors: likely a real gain, but a small one, and it costs
about 15 times the thinking time.**

| | A: planner | B: simpler pricing |
|---|---:|---:|
| VP margin A - B, a game | +98 ±49 | |
| Pairs better (both ways summed) | 75 | 69 |
| Games won by margin | 147 | 139 (2 level) |
| Plan time, median of game medians (s) | 14.1 | 0.9 |
| Slowest plan, median a game (s) | 24.3 | 2.0 |
| Slowest plan, 9 in 10 games under (s) | 37.8 | 3.2 |
| Slowest plan of the batch (s) | 61.0 | 13.6 |
| Plan seconds a game, median | 85 | 6 |
| Charges declared / contact / fell short | 1,082 / 792 / 96 | 1,488 / 1,022 / 107 |

Earlier figures of the same kind (same pairs): everything on v simpler pricing +106 ±120 (20 Nov), -6 ±109 (22 Nov); the planner alone
v simpler pricing -279 ±99 and -378 ±105.

- Games: 288 of 288 counted, all ended, none dropped. Rounds 44, 46, 48, 92, 94, 96 were played on a second try (first start refused: too
  many sessions).
- Cloud seconds; site seconds are about 1.5 times these (speed-way-forward-2026-11-30/site-measurement-2026-12-01.md).
- Before the batch, one trial game: with only the planner off, the 101 switches that need it wrote 0 rows (trial.md).

## Not checked
- Which parts of side A earn the margin (this compares the whole stack against none of it).
- Plan time per turn (games.csv holds per-game median, slowest and total only; per game in plan-times-per-game.tsv).
- Sim findings of this batch (written when the replays are added).
- Why side B declares 406 more charges (1,488 v 1,082).
