# New opponent v Baseline, seventh time, 288 games (o2wh81 at 754d668b; aim toward a kill, Q650; 24-25 December 2026)

**Verdict: no change from newopp6, and the new aim (Q650) shows no gain.** Taken game by game against newopp6, over the 271 games that
ended in both, **the new opponent's margin changed by -26 VP a game, give or take 55** (110 better, 108 worse, 53 exactly the same).
Pair by pair: -12 ±51 (133 pairs). On its own the batch reads **-118 ±54** (134 pairs, 272 ended games). By margin it won 124 games and
lost 148.

**The characters it wounds die no more often:** 34% of the enemy characters it wounded were destroyed by the end, against 40% in newopp6
(the Baseline: 45%, was 48%). **VP from its shots, war machines and magic: 99 a game in both batches** (change game by game -0 ±9, over the
same 271 games). The aim works (1,115 AIM TOWARD A KILL rows, 30 FOCUS FIRE), but it does not change what comes.

**The old opponent also changed:** main's rulebook and march test fixes are in it now (merged into o2wh81 as c4630f8011 and after), so
it is not exactly newopp6's Baseline. The setup is otherwise newopp6's: the same 144 pairs, seed 1, sides, scenario mix, rounds.txt and
rules-off list, with every switch at its default. 85 of 96 rounds pass the check in full. The 11 that fail are the rounds with a game
that stopped, and the usual two with no Baseline new-turn rows.

## The 16 games that did not end (left out of the margin and of the game-by-game change)

| Pair | Rounds | Stopped in | Side whose phase it was | Cause |
| --- | --- | --- | --- | --- |
| L0934, L1135, L0533, L1013, L0835, L1034 | both games of each (18/66, 19/67, 28/76, 30/78, 41/89, 42/90) | Shooting, at a war machine's pivot | new opponent 6, Baseline 6 | S-3d4bb8: a war machine (Great Cannon, Cathayan Grand Cannon, Grudge Thrower, Cannon) pivots to shoot and the phase never ends |
| L0733 | 53 | Shooting, at a war machine's pivot | Baseline | S-3d4bb8 |
| L0713 | 88 | Shooting, at a war machine's pivot | Baseline | S-3d4bb8 |
| L0409 | 15 | Shooting, at a Great Cannon's pivot | Baseline | S-79cf87 (same kind) |
| L2131 | 23 | Movement: "Marauder Horsemen (Icon of Darkness) could not turn ... it tries another move" | Baseline | S-fc1f59 (the old known stall) |

15 of the 16 stop at a war machine's pivot in Shooting, on both sides: 6 on the new opponent's phase and 9 on the Baseline's. This fits
the coordinator's lead (a fault on main since df0b25b2: a war machine shot with its own question at an Evasive unit). The targets are
often Evasive or Skirmish units: Glade Lord, Wardancers, Deepwood Scouts, Sisters of Avelorn, Warhawk Riders.

**Leaving them out tilts the lone figure in the new opponent's favour.** In newopp6 the same 16 games went **-578 ±239** for the new
opponent, against -98 ±69 for the other 271 (the whole batch -124). That is why the game-by-game change is given only over games
that ended in both batches. On those 271 games newopp6 read -98 and newopp7 reads -123 on its 272 ended games.

## Game by game against newopp6 (game-by-game.txt; 271 games ended in both)

| Change a game, newopp7 less newopp6 (new opponent's margin) | Change |
| --- | ---: |
| **Margin** | **-26 ±55** |
| Kills | -24 ±36 |
| Objectives | -6 ±24 |
| General and standard | +4 ±5 |
| VP won by its shots, war machines and magic (shots-vp.txt) | -0 ±9 |

None is beyond the noise.

## Do the characters it wounds die? (wounded-die.txt, scripts/wounded_die.py; counted the same way for both batches)

An enemy unit counts as wounded when one of the side's shots, war machine shots, breath weapons or spells caused it at least one wound as
the named target. A "character" is a unit whose own troop type is Character; a character inside a unit is hit through the unit, so it
counts under the unit. Units are matched to the game's unit records by order and name. Games that do not match are left out: 27 in
newopp7 (most of them the stopped games), 11 in newopp6.

| | newopp6 new opponent | **newopp7 new opponent** | newopp6 Baseline | newopp7 Baseline |
| --- | ---: | ---: | ---: | ---: |
| Games read | 277 | 261 | 277 | 261 |
| Enemy characters wounded (a game) | 121 (0.44) | 127 (0.49) | 182 (0.66) | 161 (0.62) |
| ... destroyed by the end of the game | 49 (**40%**) | 43 (**34%**) | 88 (48%) | 72 (45%) |
| ... destroyed by the next round | 33 (27%) | 32 (25%) | 64 (35%) | 46 (29%) |
| ... points wounded / points destroyed | 37,774 / 10,782 | 42,948 / 9,881 | 56,238 / 23,009 | 51,423 / 17,973 |
| Other enemy units wounded (a game) | 650 (2.35) | 562 (2.15) | 790 (2.85) | 725 (2.78) |
| ... destroyed by the end | 52% | 52% | 61% | 61% |

It wounds a few more characters (0.49 a game, was 0.44) and finishes fewer of them (34%, was 40%). Of the 43 it did destroy, combat
finished 14, its war machines 13, magic 9 and shots 6. Its other targets die as often as before (52%). The Baseline still finishes
more of both.

## VP from shots, war machines and magic (shots-vp.txt; the 271 games ended in both)

| VP won a game | newopp6 | newopp7 |
| --- | ---: | ---: |
| New opponent (shots / war machines / magic) | 99 (26 / 42 / 31) | 99 (21 / 46 / 32) |
| Baseline (shots / war machines / magic) | 166 (69 / 41 / 55) | 168 (63 / 52 / 53) |

## Where the gap is now (the where-542 table, scripts/w542; units figures there are over 288, so read the shots table above instead)

| A game, new opponent v Baseline | Fifth (23cd187c) | Sixth (e2c7686e) | **This (754d668b)** |
| --- | ---: | ---: | ---: |
| **Margin** | -101 ±56 | -126 ±59 | **-118 ±54** (272 games) |
| Kills | 591 v 723 | 594 v 747 | 561 v 721 |
| Objectives | 608 v 576 | 605 v 570 | 607 v 568 |
| General and standard | 38 v 39 | 37 v 43 | 35 v 36 |
| Inches moved | 115 v 116 | 113 v 116 | 116 v 116 |
| Charges declared | 4.5 v 5.6 | 4.7 v 5.6 | 4.9 v 5.7 |
| Charges landed in a flank or rear | 1.23 v 2.11 | 1.27 v 2.14 | 1.44 v 2.24 |
| Own charges' net (by the next round, each unit once) | +133 v +66 | +173 v +56 | +148 v +57 |
| Moves settled by the tie-break, of tie-break or points | 76 of 100 | 77 of 100 | 78 of 100 |

**Claimed against came** on 1,247 charges: claimed +76 VP a charge, came +52 by the next round (won 91, lost 39), about 1.5 times too
much (newopp6 1.25).

## How often the old opponent still decides (each decision once)

| | newopp5 | newopp6 | **newopp7** |
| --- | ---: | ---: | ---: |
| Spells cast or not cast | 1,279 | 339 | **249** |
| Dispels | 720 | 451 | **400** |

## Every error line (errors.txt; all 259 are on the new opponent's side)

93 of 288 games have at least one; **0.9 a game (newopp6 2.2)**.

| Step | Lines | newopp6 |
| --- | ---: | ---: |
| **Turn plan** (the Baseline's turn plan) | **0** | 150 |
| **Deployment fight read** | **7** | 151 |
| Inside Computer rows (shots) | 59 | 56 |
| Move | 51 | 57 |
| Spell | 36 | 88 |
| Reaction | 24 | 16 |
| Combat | 23 | 56 |
| Charge | 16 | 20 |
| Other (inside SpellHeldBack, SpellNotCast, MissileNotTried, OpponentRule rows) | 43 | 50 |

**"A spell cast in a challenge is not read": 0** (was 47). "Holds fire": 20 (was 13). "A challenge stands with no answer given": 0.
The largest kinds left: "a fight read would write: a vortex on the way", "no blows", and a spell's fight with no blow struck
(Hammerhand, Fist of Gork).

## Time limits and turn times (scripts/turn_times.py; time limits are lifted in sims, OWWT_SIMULATE=1)

No time limit was hit.

| Per game round | New opponent | Baseline | newopp6 new opponent / Baseline |
| --- | ---: | ---: | ---: |
| Average / median | 8.4 s / 7.1 s | 11.1 s / 9.5 s | 8.8 / 7.6 s; 12.2 / 10.4 s |
| Slowest | 60.5 s | 65.6 s | 57.1 s; 78.0 s |
| Single waits over 5 s / longest | 393 of 37,203 / 36.5 s | 866 of 30,641 / 29.9 s | 412 / 33.6 s |

The longest single wait is the same position as in newopp6: round 71 L2235, turn 2, a charge reaction (Stand & Shoot reads 14.9 s,
Fire & Flee reads 14.0 s). Fire & Flee and Counter Charge are still not checked on the dice.

## Every-batch checks

Overlaps: 10 real in 10 games (newopp6 14), the last mover was the new opponent 6 times and the Baseline 4. "Sequence contains no
elements": 0. Picks priced above twice the unit's points 32 v 415; units set up twice without charging 42 v 260 (the new opponent's side
reads low: it writes fewer JOB SPLIT lines).

- **Replays:** WarhammerOldWorldSimulator, branch claude/project-thread-jn1klg, commit 3d3fdbdb77.
- **Archive:** OldWorldSimulations, the same branch, commit 66a9333.
