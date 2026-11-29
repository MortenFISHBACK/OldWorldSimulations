# ONE VOLLEY ONE UNIT, head-to-head 288 (2026-11-29, build a11470bc)

**Verdict: the new side scores more. +76 ±34 VP a game (pair average, ± one standard error, 144 pairs)**, about 2.2 standard errors
from nothing. A real gain is likely but not certain; it is small next to a game's noise.

| | |
| --- | ---: |
| Games finished | 288 of 288 |
| Margin, new minus old (VP a game, pair average, ± one standard error) | +76 ±34 |
| Wins / draws / losses for the new side | 152 / 0 / 136 |
| Pairs better / worse / same game both ways | 57 / 48 / 39 |
| Minutes a game (median, 3 side by side) | 15.8 |
| Rule rows (the new side only; none on the old side) | 1,450 in 213 games, 263 of them on a pick it changed |

Sides: the same 144 WTC pairs, seed 1, scenario mix, both ways (96 rounds of 3). Off on both: no-charge-now-goals, goal-forecast-log,
same-check, least-loss. Old side only: one-volley-one-unit.

## Proof before the batch (3 of the finding's 12 games, same seeds, switch on, counter patch)

| | Plans | Volleys counted on 2+ units of ours |
| --- | ---: | ---: |
| Second table, the rows' units priced as the table priced them | 36 | 0 |
| Same rows, priced the old way | 36 | 49 (in 21 plans, 702 VP that cannot happen) |

The finding's example (L0135 turn 2, the Ungors' bow volley on Deepwood Scouts 28 VP and Wardancers 2 30 VP): now carried by Wardancers 2 only.
The counter patch did not change the games (same scores with and without it).

## Thinking time: no cost

In the 288 (3 games side by side): a plan's median 18.2 s on the new side v 18.1 s on the old; a game's slowest plan (median over
games) 44.3 s v 44.4 s; plan seconds a game 137 v 136. On the 3 proof games played one way and the other: 1,211 s v 1,344 s in all.
So the rule costs no seconds. The 30 s bar for every plan is still not met, with or without it (the slowest plan was over 30 s in 219
of 288 games on the new side, 223 on the old).

## The two parts left out (counted on the 3 proof games, 72 plans)

1. **"Shot dead" chance** (the older figure, PShotDownAt, every shooter for every unit, used for the chance of being destroyed): 64 of 253
   rows carry 1% or more; in 4 of 36 second-table plans two such rows share a shooter. How much it moves a pick is not counted.
2. **A unit priced before its friends**: of 151 cases where a unit's volley was carried by a friend at the end, every unit was priced with
   carriers at some point (the look back); 9 were shooting rows, which the table does not price again, so their own pick kept the double count.

## Not checked

- Why the gain comes (which moves changed and what they won). The pair results spread widely (-1,174 to +1,675).
- The live site does not use this rule at all (off there) and its older risk sum is unchanged.

Sim bugs: no new kind caused by the switch; S-94acee (new, turn-6 overlap, Grudge Thrower on Cairn Wraith) appeared both ways in pair L0524;
S-85157c (new, turn-6 overlap) once; S-67c2af (back) once.
Replays: deploy/sim-replays/ov-* on claude/project-thread-p2i3jm.
