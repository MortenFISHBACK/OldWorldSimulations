# New opponent v Baseline, fourth time, 288 games (o2wh81 at de452207; 24 December 2026)

**Verdict: clearly better than last time, still behind. The new opponent loses by 335 VP a game, give or take 61** (285 ended games,
141 pairs), against **-542 ±50** on 00a8f649. The gain of about 207 VP a game is roughly 2.6 times the combined noise. It won 125 games
by margin and lost 160 (last time it won 87 and lost 200). Of the 141 pairs it did better in 44 and worse in 97. Three games did not end;
they are left out of the margin (below).

Setup as in newopp3-288: side A = the new opponent (OWWT_NEW_OPPONENT on Mine in rounds 1-48 and on Opponent in rounds 49-96), side B =
the Baseline. Both sides play the new turn with the site's simple pricing (128 tags). The same 144 pairs, seed 1, scenario mix. The
switches are as the code starts them (checked in the trial log, trial.md). ON: deployment with its drop order, dispels, and move spells
that lend Fly. OFF: Khsar's Incantation, the equal spots order, set-ups, restrain, the after-fight choice, and spells cast in a fight.
93 of 96 rounds pass the check in full. The other 3 each have a game where the Baseline wrote none of its charge or hunt rows, as in
every earlier batch.

## VP a game, three ways (vp-splits.txt; margin a game over games, not pairs, so the first line differs a little from -335)

| Games | Number | Margin | Won by the new opponent | Error lines a game |
| --- | ---: | ---: | ---: | ---: |
| All ended games | 285 | -327 ±67 | 125 | 8.0 |
| Without an overlap (a unit moved on top of another) | 242 | -341 ±72 | 105 | 8.0 |
| With an overlap | 43 | -250 ±190 | 20 | 7.9 |
| Fewest error lines (0-4 a game) | 95 | -272 ±108 | 39 | 1.9 |
| Middle (4-9 a game) | 95 | -281 ±119 | 46 | 6.1 |
| Most error lines (9-54 a game) | 95 | -430 ±124 | 40 | 15.9 |

**Leaving games out can bend the result by itself.** Longer and bloodier games have more of both overlaps and error lines, so these groups
are not like for like. A "games without any error" line is not given: 274 of 288 games have at least one.

**Overlaps (overlaps.tsv, the build thread's overlaps.py):** 75 rows in 43 games. 22 are 0.03" or less, which is rounding, mostly at the
table edge, and are left out. Of the 53 real ones, the unit that moved last belonged to the **new opponent 43 times and the Baseline 10
times**. By move: remaining move 32, march 11, chariot runners 4, charge 3, reserve move 2, follow up 1. "Last to move" is usually, but not
always, the cause.

## Where the gap is now (the table from where-542-goes-2026-12-22; both batches counted with the same scripts, scripts/w542)

| A game, new opponent v Baseline | Third batch (00a8f649) | This batch (de452207) |
| --- | ---: | ---: |
| **Margin** | **-542 ±50** | **-335 ±61** |
| Kills | 478 v 791 | 496 v 780 |
| Objectives | 468 v 670 | **590 v 610** |
| General and standard | 26 v 50 | 28 v 51 |
| Inches moved (marches + other moves) | 59 v 118 | **119 v 118** |
| Charges declared | 4.2 v 5.4 | 4.3 v 5.8 |
| Charges landed in a flank or rear | 1.15 v 2.14 | 1.11 v 2.29 |
| Points won by its own charges, less its chargers lost (by the next round, each unit once) | +39 v +197 | +78 v +160 |
| Points of units lost to shots, war machines and magic | 165 v 77 | **194 v 83** |
| Moves the calculation chose, a game | 22.3 | 49.7 |
| ... settled by the tie-break, of those settled by tie-break or points | 82 of 100 | 79 of 100 |
| ... of which "nearer to an objective" | 11.6 a game | 28.8 a game |

What changed: the new opponent now **moves as far as the Baseline** (119 v 118 inches) and has **almost closed the objectives gap**
(-20, was -202). Its own charges net twice as much (+78, was +39). Kills are still -284, and it **loses more to shots and magic than before**
(194, was 165), now 111 VP a game more than the Baseline. Most of its moves are still settled by the tie-break. Claimed against came on
1,149 charges with a price: claimed +70 VP a charge, came +28 by the next round (won 85, lost 57), so about 2.5 times too much (last time
four times).

## How often the old opponent still decides (baseline-decides.txt)

Lines marked "NEW OPPONENT NOT BUILT" on the new opponent's side, each decision once:

| Decision left to the Baseline | Number | A game |
| --- | ---: | ---: |
| Spells cast or not cast (aimed by the page 768, not a magic missile or no target 616, Enchantment 261, Conveyance 161, Hex 146, Vortex 135) | 1,730 | 6.0 |
| Dispels of a spell that is not a magic missile, or is still in play | 478 | 1.7 |

The code also leaves these to the Baseline without a line to count them by: spells cast in a fight, Khsar's Incantation, the after-fight
choice (follow up, restrain), a Fanatic's way and an arrival's spot, and any small answer or fight pick its reads do not cover. The
Baseline's own turn plan still runs each Strategy phase for the new opponent's units; 210 error lines say it "is not made for the new
opponent".

## Every error line (errors.txt; all 2,248 are on the new opponent's side)

274 of 288 games have at least one; 7.8 a game.

| Step | Lines | Largest kinds |
| --- | ---: | --- |
| Combat | 614 | a challenge stands with no answer given 187; Dances of Loec must be chosen first 88; the result step rolls a die 11 |
| Move | 416 | no fight found after the charge (Fell Bats 26, Grand Cannon 13 ...); item re-roll pools (Prince 21 ...); Grand Banner of Superiority result 17 |
| Reaction | 341 | the flee is not worked out 74; a redirected charge 66; Fire & Flee 60; Counter Charge 20 |
| Inside Computer rows (shots) | 294 | wounds not resolved as one batch 130; a die rolled while the shot was worked out 44; the champion's share 43. **78 end in "holds fire"** |
| Charge | 233 | Grand Banner of Superiority result 21; no charge makes contact 16; Troll Vomit 20 |
| Turn plan | 210 | the Baseline's turn plan, which is not made for the new opponent |
| Spell | 58 | too many ways the dice fall 26; the wound step under an item re-roll pool 14 |
| Deployment drop | 27 | the place maker found no legal place |
| Other | 55 | inside SpellHeldBack, MissileNotTried, OpponentRule and SpellNotCast rows; 1 optional action |

**"A challenge stands with no answer given"** (counted apart; the build thread found the cause: the other side challenged first): 187 lines
in 66 games, **87 fights, 0.30 a game**, 1.3 a game where it shows. The new opponent then takes the plain answer and the plain weapon.

**Against the third batch:** its logs have **no OPPONENT ERROR lines at all**, because the new opponent then wrote "not by the calculation"
and "could not read" fallbacks instead (errors-newopp3.txt), so errors a game cannot be compared line for line. The nearest counts
there: 121 unread charges, 312 reactions, 480 unread shots and 1,447 spells passed to the Baseline.

## Time limits hit

20 in all, every one on the new opponent: 18 moves where a better spot was set aside "out of time", and 2 charges where "the turn's time
for charges ran out" (last batch 15). None stopped a game.

## Turn times (ended games; turn-times.txt)

| Per game round (its own turn plus its reactions) | New opponent | Baseline |
| --- | ---: | ---: |
| Average / median | **7.8 s / 6.1 s** (was 16.6 / 14.1) | 11.0 s / 9.4 s |
| Slowest | 253.3 s | 64.4 s |
| Over 5 s / over 15 s / over 30 s (of 1,995) | 1,153 / 241 / 20 | 1,470 / 540 / 56 |
| Single waits over 5 s / longest | 247 of 37,774 / 134.9 s | 867 of 32,091 / 30.9 s |

The longest single wait was a challenge choice: 134.9 s in round 85 L0130, turn 5 Combat ("issues no challenge"). Its largest parts were
moves (4,689 s, 0.40 s a row), magic (2,744 s) and picks (2,144 s). Charges took 1,984 s, 1.55 s a question (was 6.8 s). A game took 3.3
minutes (median), against 4.4.

## The games that never ended (all left out of the margin)

| Game | Stop | Side |
| --- | --- | --- |
| Round 42 L1017, turn 2 Movement (Drawn Battlelines, dice seed 1864) | "The given key '(12133,12141, 12148)' was not present in the dictionary", right after its charges (4.9 s) | **new opponent** |
| Round 9 L1527, turn 2 Movement (Drawn Battlelines, dice seed 1715) | **"Sequence contains no elements"** after "CHARGE NOT DECLARED: the charge list does not offer this unit"; also OPPONENT ERROR Brain.ContextAsync.Assessment x2, ScriptedOpponentBrain.AssessAsync x1 | Baseline |
| Round 81 L1633, turn 6 Movement | "Sequence contains no matching element" after the Green Knight's charge | Baseline |

All three hit the 3-minute phase limit after the computer stopped on an exception, not by thinking too long. "Sequence contains no
elements" came back once (seq-no-elements.txt), on the Baseline.

## Every-batch checks (scripts/extra.py, from JOB SPLIT lines; the new opponent's own moves write fewer, so its side reads low)

| | New opponent | Baseline |
| --- | ---: | ---: |
| Picks priced above twice the unit's points | 80 | 446 |
| Units set up twice running without charging | 184 | 280 |

Failed pushes to simulation-data in some parts did no harm: every round's games were packed into the batch folder from the part's own copy.

- **Replays:** WarhammerOldWorldSimulator, branch claude/project-thread-jn1klg, commit 37a2abbd54 (96 rounds; on the replay page after the next push to main).
