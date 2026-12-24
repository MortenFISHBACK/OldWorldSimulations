# New opponent v Baseline, sixth time, 288 games (o2wh81 at e2c7686e; 24 December 2026)

**Verdict: no change from newopp5.** Taken game by game against newopp5 (same pairs, seeds, sides and the same Baseline), **the new
opponent's margin changed by -21 VP a game, give or take 54** (287 games in both; 135 better, 124 worse, 28 exactly the same). Pair by
pair: -24 ±55 (143 pairs). On its own the batch reads **-126 ±59** (143 pairs, 287 ended games), against -101 ±56 last time. By margin
it won 137 games and lost 150 (last time 140 and 148).

What was new on this head is all ON by default: spells in a fight, its own Hexes, Enchantments and some Vortices, dispels of lasting
spells, ways out of his charge, and nothing counted from a turn of his that never comes. Reactions weighed over his Charge roll are
OFF. The rest is as in newopp5. The Baseline is the same player as in newopp5 (main b7f7dd45's; two old-v-old games line for line the
same, per the build thread). The setup is newopp5's: the same 144 pairs, seed 1, scenario mix, rounds.txt and rules-off list. 94 of 96
rounds pass the check in full. The other 2 (rounds 3 and 94) each have a game where the Baseline wrote none of its new-turn rows, as in
every batch.

**One game did not end:** round 31, L1216-4-1, turn 4 Movement. It was stopped by **the Baseline**: after a failed march test, The
Green Knight could not reach the spot its HUNT priced (sim bug S-32ad45, a fix is on its way). It is left out of the margin and out of
the game-by-game change.

## Game by game against newopp5 (game-by-game.txt, scripts/game_by_game.py)

| Change a game, newopp6 less newopp5 (new opponent's margin) | Change |
| --- | ---: |
| **Margin** | **-21 ±54** |
| Kills (its kills VP less his) | -20 ±35 |
| Objectives | +4 ±22 |
| General and standard | -5 ±5 |

None is beyond the noise.

## VP a game, three ways (vp-splits.txt; margin a game over games, not pairs)

| Games | Number | Margin | Won | Error lines a game | newopp5: number, margin |
| --- | ---: | ---: | ---: | ---: | --- |
| All ended games | 287 | -124 ±67 | 137 | 2.3 | 288, -101 ±64 |
| Without an overlap | 273 | -147 ±68 | 130 | 2.3 | 274, -109 ±66 |
| With an overlap | 14 | +317 ±376 | 7 | 2.2 | 14, +48 ±334 |
| Fewest error lines (0 a game) | 95 | -207 ±104 | 42 | 0.0 | 96, -193 ±103 |
| Middle (0-2 a game) | 96 | +64 ±110 | 56 | 1.1 | 96, -5 ±113 |
| Most error lines (2-21 a game) | 96 | -230 ±132 | 39 | 5.8 | 96, -106 ±118 |

**Leaving games out can bend the result by itself.** Longer and bloodier games have more of both overlaps and error lines, so these groups
are not like for like.

**Overlaps (overlaps.tsv):** 33 rows in 32 games. 19 are 0.03" or less, which is rounding. **14 are real, in 14 games** (was 15). The
unit that moved last belonged to the new opponent 6 times and the Baseline 8 times. By move: follow up 3, chariot runners 2, march 2,
overrun 2, charge 1, pursuit 1, remaining move 1, break test move 1, target turns to align 1.

## Where the gap is now (the where-542 table, scripts/w542)

| A game, new opponent v Baseline | Fourth (de452207) | Fifth (23cd187c) | **This (e2c7686e)** |
| --- | ---: | ---: | ---: |
| **Margin** | -335 ±61 | -101 ±56 | **-126 ±59** |
| Kills | 496 v 780 | 591 v 723 | 594 v 747 |
| Objectives | 590 v 610 | 608 v 576 | 605 v 570 |
| General and standard | 28 v 51 | 38 v 39 | 37 v 43 |
| Inches moved (marches + other moves) | 119 v 118 | 115 v 116 | 113 v 116 |
| Charges declared | 4.3 v 5.8 | 4.5 v 5.6 | 4.7 v 5.6 |
| Charges landed in a flank or rear | 1.11 v 2.29 | 1.23 v 2.11 | 1.27 v 2.14 |
| Points won by its own charges, less its chargers lost (by the next round, each unit once) | +78 v +160 | +133 v +66 | **+173 v +56** |
| Points of units lost to shots, war machines and magic | 194 v 83 | 185 v 107 | 174 v 100 |
| Moves the calculation chose, a game | 49.7 | 50.9 | 50.7 |
| ... settled by the tie-break, of those settled by tie-break or points | 79 of 100 | 76 of 100 | 77 of 100 |

**Claimed against came** on 1,239 charges with a price: claimed +77 VP a charge, came +62 by the next round (won 96, lost 34). That is
about 1.25 times too much (last time 1.4).

## How often the old opponent still decides (baseline-decides.txt; each decision once, counted as in newopp5)

| Decision left to the Baseline | This batch | newopp5 |
| --- | ---: | ---: |
| Spells cast or not cast (aimed by the page 160, Hex 87, Vortex 63, Enchantment 29) | **339** | 1,279 |
| Dispels of a spell that is not a magic missile (329), or is still in play (122) | **451** | 720 |

## Every error line (errors.txt; all 644 are on the new opponent's side)

178 of 288 games have at least one; **2.2 a game (was 1.8)**.

| Step | Lines | newopp5 | Largest kinds now |
| --- | ---: | ---: | --- |
| Deployment fight read | 151 | 151 | "its charge reaches him from none of the places tried" |
| **Turn plan** | **150** | 134 | the Baseline's turn plan, which is not made for the new opponent |
| Spell | 88 | 6 | **"a spell cast in a challenge is not read" 47**; "a fight read would write: GameActionLog" 11; a die rolled while the spell was read 7 |
| Move | 57 | 41 | "a fight read would write: a vortex on the way"; no fight found after the charge; no blows |
| Combat | 56 | 31 | "a fight read would write: GameActionLog" 8+; attacks re-aimed after the attacker's own losses; Stomp Attacks |
| Inside Computer rows (shots) | 56 | 67 | wounds in more than one batch; **13 end in "holds fire"** (was 20) |
| Charge | 20 | 27 | |
| Reaction | 16 | 17 | |
| Other | 50 | 51 | inside SpellHeldBack, SpellNotCast, MissileNotTried and OpponentRule rows |

**Turn-plan lines did not fall to the damaging Vortices.** All 150 come from fights, not from spells: "[turn plan] the fight /
FightOnlyAsync" 75 and "the fight / CastsByFiguresAsync" 75. Each fight read asks the Baseline's turn plan once in each.

**"A spell cast in a challenge is not read": 47 lines in 28 games.** The spells they name are mostly Spectral Doppelganger (58 mentions)
and Hammerhand (30), then Daemonic Familiars (6) and Hand of ... (4).

"A challenge stands with no answer given": 0. "Sequence contains no elements": 0. "Attacks re-aimed after the attacker's own losses"
still shows; the build thread fixed it after this head.

**Fire & Flee and Counter Charge** write no error lines. Neither has been checked on the dice yet.

## Time limits hit

**None.** In a sim the new opponent's own time limits are lifted (OWWT_SIMULATE=1), so the waits below are its full thinking time.

## Turn times (scripts/turn_times.py; time limits lifted in sims)

| Per game round (its own turn plus its reactions) | New opponent | Baseline | newopp5 new opponent / Baseline |
| --- | ---: | ---: | ---: |
| Average / median | 8.8 s / 7.6 s | 12.2 s / 10.4 s | 8.1 / 7.0 s; 10.9 / 9.4 s |
| Slowest | 57.1 s | 78.0 s | 80.2 s; 48.2 s |
| Over 5 s / over 15 s / over 30 s (of 2,014) | 1,390 / 262 / 26 | 1,521 / 619 / 113 | 1,387 / 181 / 14 |
| Single waits over 5 s / longest | 412 of 38,979 / 33.6 s | 989 of 32,227 / 37.6 s | 294 / 44.7 s |

The Baseline is the same player as last time and is also about 12% slower, so part of the rise is likely the machines. The longest single
wait was a charge reaction: 33.6 s in round 71 L2235, turn 2 Movement, of which Stand & Shoot reads took 13.4 s and Fire & Flee reads
12.9 s. Its largest parts were moves (5,818 s, 0.49 s a row, was 0.39), deployment drop (2,224 s), picks (2,164 s), magic (1,838 s)
and charges (1,339 s). A game took 3.6 minutes (median).

## Every-batch checks (scripts/extra.py, from JOB SPLIT lines; the new opponent's own moves write fewer, so its side reads low)

| | New opponent | Baseline |
| --- | ---: | ---: |
| Picks priced above twice the unit's points | 31 | 407 |
| Units set up twice running without charging | 45 | 256 |

- **Replays:** WarhammerOldWorldSimulator, branch claude/project-thread-jn1klg, commit ebc69243f3 (96 rounds; on the replay page after the next push to main).
- **Archive:** OldWorldSimulations, the same branch, commit eaab8cb.
