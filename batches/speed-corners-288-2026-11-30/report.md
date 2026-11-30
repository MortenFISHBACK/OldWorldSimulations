# Speed corners 3 and 6 against main: 288 games head-to-head (2026-11-30)

Build 7dd84727 on claude/project-thread-1bv5fj. New side: corner 3 FIRST LEGAL SPOT and corner 6 ONLY WANTED CHARGES (line 1: the charger
is more likely to lose than win) on. Old side: both off. Corner 4 off on both sides (Morten's card, 16:04 CET). 144 pairs, each played with
the new side as Mine (rounds 1-48) and as Opponent (rounds 49-96). All 288 games ended; no crashes.

## Verdict

No measurable change in VP margin, and plans are about a quarter faster.

| | New (3 + 6) | Old (main) |
| --- | --- | --- |
| VP margin, pair average new minus old | -7 ±43 (1 SE) | |
| Games won by margin | 147 | 141 |
| Pairs better / worse | 68 | 76 |
| Typical plan (median of a game's plans), median over games | 11.7 s | 16.2 s |
| Slowest plan of a game, median over games | 37.4 s | 40.7 s |
| Plan seconds in a game, median | 96.8 s | 119.6 s |

-7 ±43 is well inside the noise (one SE is 43 VP; a clear result needs about two SE).
Seconds are machine seconds on the part sessions (several games side by side), not site seconds.

## Charges (all 288 games, per side)

| | Declared | Front | Flank | Rear | Contact | Fell short |
| --- | --- | --- | --- | --- | --- | --- |
| New | 1,173 | 604 | 411 | 158 | 835 | 100 |
| Old | 1,200 | 589 | 461 | 150 | 880 | 94 |

Flank charges -11%, contacts -5%, fell short 100 v 94. Declared -2%.

## Checks

- Rule rows only on the new side: ONLY WANTED CHARGES 1,723 rows, FIRST LEGAL SPOT 250 rows, none on the old side.
- Look-over for copies of core services before the batch: none.
- Sim findings: one new, S-513048 (set-up check, found late in turn 6: Opponent Glade Lord overlaps Tree Kin 1 by 0.81", game L1535,
  round 81). The rest are known (S-610dea 76, S-a2efd3 55, S-10a0bc 15, S-403abe 10, S-8468aa 1).

## Where

- Replays: deploy/sim-replays/sc-*-7dd8472-r1..r96 on claude/project-thread-1bv5fj (b27c8ad9); they replace rs-* on the site list.
- Logs: OldWorldSimulations, batches/speed-corners-288-2026-11-30, branch claude/project-thread-1bv5fj.
- Merge script: merge.py (this folder).
