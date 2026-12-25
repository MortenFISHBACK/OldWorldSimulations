# New opponent v Baseline, eighth time, 288 games: Morten's order for equal spots on (Q656; o2wh81 at e39e6d88; 25 December 2026)

**Verdict against the stop line:**
- **Do the lords fight as early as the old opponent's? Yes, now within the noise.** Lords' points in a fight by round 2: 236 against
  the old opponent's 248, a gap of -12 ±22 (newopp7: 177 v 234, -56 ±20).
- **Is the margin better? Better, but not clear of the noise.** Game by game against newopp7, over the 272 games that ended in both,
  **the new opponent's margin changed by +97 VP a game, give or take 67** (144 better, 121 worse, 7 the same). That is about 1.4 times
  its noise. Kills +68 ±43, objectives +34 ±29. Pair by pair: +85 ±65.
- On its own the batch reads **-21 ±60** (144 pairs). **All 288 games ended**, and all 96 rounds pass the check.

**The one setting under test** was OWWT_Q625=on, set in run-part.sh before the program starts, for every unit of the new opponent
(`NearestObjectiveOrEnemy`: a spot where the unit can shoot, then the one nearest an objective or an enemy, then stay put). It is on:
the new opponent's moves say "tie-break: nearer to an objective or an enemy" **7,647 times** (newopp7: 0, and "nearer to an objective"
alone 7,791 times; here 0). The trial part (rounds 48 and 96) showed it in every game before the other parts went out.

**Not the only difference from newopp7:** e39e6d88 also carries main 37bab88b's Panic order fix and the two stop fixes, **on both sides**.
They can change a game, so part of the change may be theirs (the 16 games that stopped last time ended here). The Baseline is otherwise the same player as in newopp7.

## Game by game against newopp7 (game-by-game.txt; 272 games ended in both)

| Change a game, newopp8 less newopp7 (new opponent's margin) | Change |
| --- | ---: |
| **Margin** | **+97 ±67** |
| Kills | +68 ±43 |
| Objectives | +34 ±29 |
| General and standard | -4 ±6 |
| VP won by its shots, war machines and magic (shots-vp.txt) | +2 ±11 |

**The 16 games that did not end in newopp7** all ended here. Apart from the margin: the new opponent made **+64 ±276** a game in them
(in newopp6 the same games went -578). That is +642 ±338 against newopp6 on those games, but 16 games are too few to read much into.
On the other 272 it made -26. The biggest swings are L0713 round 88 (+2,959, was -922), L0733 round 53 (-1,454, was +26) and
L0409 round 15 (-981, was +414).

## Lords (characters of 150 points or more; lords-fight.txt and lords-distance.txt, the finding's scripts in scripts/w101)

| A game | newopp7 new | newopp7 old | **newopp8 new** | newopp8 old |
| --- | ---: | ---: | ---: | ---: |
| Lords' points | 699 | 704 | 700 | 700 |
| **Points in a fight by round 2** | 177 | 234 | **236** | 248 |
| Points that never fight | 258 | 162 | 182 | 154 |
| VP the lords earn | 272 | 323 | **365** | 360 |
| **A lone lord's distance to the nearest enemy after its move, round 2** | 14.6" | 10.9" | **12.6"** | 9.8" |
| ... rounds 3 and 4 | 12.4", 11.4" | 9.0", 8.5" | 10.2", 10.2" | 8.1", 7.9" |
| ... within 12" after round 2 | 46% | 63% | 56% | 70% |

The lords close in but still stand about 3" further back than the old opponent's. They now fight as early (the gap is inside its
noise) and earn as much (+5 ±36, was -51 ±32).

## VP round by round (rounds-and-charges.txt, the finding's rounds.py; net = new opponent less old, a game)

| Round | newopp7 round net | **newopp8 round net** | newopp8: shots net / fights net / objectives net |
| --- | ---: | ---: | --- |
| 1 | +18 ±7 | +13 ±7 | -1 / +4 / +12 |
| 2 | +10 ±15 | +9 ±16 | -17 / +9 / +16 |
| 3 | -19 ±19 | -1 ±20 | -9 / -2 / +11 |
| 4 | -16 ±20 | -6 ±21 | -18 / +12 / +3 |
| **5** | **-59 ±19** | **-36 ±20** | -20 / -12 / -8 |
| **6** | **-51 ±15** | **-39 ±17** | -18 / -15 / -11 |
| End of game | -13 ±7 | -19 ±7 | |

Rounds 5 and 6 still lose, but by about 35 VP less between them. The rows add up to less than the margin, as in the finding (it counts
only units lost and objectives, by round).

## Charges a round (the finding's byround.py)

| Charges declared, a game, rounds 1-6 | New opponent | Old opponent |
| --- | --- | --- |
| newopp7 | 0.35, 1.23, 0.99, 0.97, **0.76, 0.61** (4.9) | 0.12, 1.34, 1.10, 1.14, 1.03, 0.94 (5.7) |
| **newopp8** | 0.35, 1.44, 1.32, 1.06, **0.78, 0.65** (5.6) | 0.23, 1.33, 1.28, 1.08, 1.03, 0.83 (5.8) |

More charges in rounds 2 and 3. Rounds 5 and 6 are barely changed and still under the old opponent's.

## Error lines (errors.txt; all 249 on the new opponent's side)

98 of 288 games have at least one; **0.9 a game** (newopp7 259 lines, 0.9 a game). By step: inside shot rows 62, move 46, spell 32,
inside SpellHeldBack 25, charge 24, inside SpellNotCast 19, reaction 13, combat 11, deployment fight read 7, other 10. Turn plan 0,
"a spell cast in a challenge is not read" 0, "a challenge stands with no answer given" 0, "holds fire" 13.

## Also counted

- **The old opponent still decides** 237 casts and 447 dispels (newopp7 249 and 400).
- **No time limit hit** (they are lifted in sims, OWWT_SIMULATE=1).
- **Turns:** 7.9 s a game round on average (median 6.6 s) against the Baseline's 10.6 s; newopp7 8.4 v 11.1.
- **The longest single wait** was 46.2 s, in round 26 L0226, turn 5 Movement: "his charge read at a spot (whole)" took 46.0 s over 33
  calls.
- **VP from shots, war machines and magic**, over the 272 games: the new opponent's 101 a game (newopp7 99), the old opponent's 189
  (167).

- **Replays:** WarhammerOldWorldSimulator, branch claude/project-thread-jn1klg, commit c3b20736cc.
- **Archive:** OldWorldSimulations, the same branch, commit (this archive commit; see INDEX.md).
