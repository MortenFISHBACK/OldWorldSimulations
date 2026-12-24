# New opponent v Baseline, fifth time, 288 games (o2wh81 at 23cd187c; 24 December 2026)

**Verdict: a big step up, and close to even. The new opponent loses by 101 VP a game, give or take 56** (all 288 games ended, 144
pairs), against **-335 ±61** on de452207. The gain of about 234 VP a game is about 2.8 times the combined noise. It won 140 games by
margin and lost 148 (last time 125 and 160). Of the 144 pairs it did better in 61 and worse in 83. **Every game ended** (last time 3 did
not).

**Not like for like on one point:** the Baseline is now main b7f7dd45's player. It carries the rule fixes made on main since newopp4.
Part of the change in the Baseline's own figures (kills down, objectives down) can come from that, not from the new opponent.

Setup as in newopp4-288. Side A is the new opponent (OWWT_NEW_OPPONENT on Mine in rounds 1-48 and on Opponent in rounds 49-96). Side B
is the Baseline. Both sides play the new turn with the same simple pricing, on the same 144 pairs, seed 1, and the same scenario mix.
Every switch is at its default, as the build thread confirmed. ON: placing, move again, move spells, deployment with its drop order,
dispels, contact first, combat choices. OFF: Khsar's Incantation, move-spell set-ups, set-ups, the equal spots order, restrain, the
after-fight choice, and spells in a fight. 94 of 96 rounds pass the check in full. The other 2 (rounds 76 and 94) each have a game where
the Baseline wrote none of its new-turn rows, as in every earlier batch.

## VP a game, three ways (vp-splits.txt; margin a game over games, not pairs)

| Games | Number | Margin | Won by the new opponent | Error lines a game | newopp4: number, margin, errors a game |
| --- | ---: | ---: | ---: | ---: | --- |
| All ended games | 288 | **-101 ±64** | 140 | 1.9 | 285, -327 ±67, 8.0 |
| Without an overlap | 274 | -109 ±66 | 133 | 1.9 | 242, -341 ±72, 8.0 |
| With an overlap | 14 | +48 ±334 | 7 | 1.4 | 43, -250 ±190, 7.9 |
| Fewest error lines (0 a game) | 96 | -193 ±103 | 43 | 0.0 | 95 (0-4), -272 ±108, 1.9 |
| Middle (0-2 a game) | 96 | -5 ±113 | 50 | 0.9 | 95 (4-9), -281 ±119, 6.1 |
| Most error lines (2-21 a game) | 96 | -106 ±118 | 47 | 4.8 | 95 (9-54), -430 ±124, 15.9 |

**Leaving games out can bend the result by itself.** Longer and bloodier games have more of both overlaps and error lines, so these groups
are not like for like. The three error groups no longer differ beyond the noise.

**Overlaps (overlaps.tsv, the build thread's overlaps.py):** 34 rows in 30 games. 19 are 0.03" or less, which is rounding, and are left
out. **15 real ones in 14 games (was 53 in 43).** The unit that moved last belonged to the **new opponent 7 times and the Baseline 8
times** (was 43 and 10). By move: follow up 4, chariot runners 3, charge 2, overrun 2, reserve move 2, remaining move 1 (was 32), break
test move 1.

## Where the gap is now (the where-542 table; all three batches counted with the same scripts, scripts/w542)

| A game, new opponent v Baseline | Third (00a8f649) | Fourth (de452207) | **This (23cd187c)** |
| --- | ---: | ---: | ---: |
| **Margin** | -542 ±50 | -335 ±61 | **-101 ±56** |
| Kills | 478 v 791 | 496 v 780 | **591 v 723** |
| Objectives | 468 v 670 | 590 v 610 | **608 v 576** |
| General and standard | 26 v 50 | 28 v 51 | **38 v 39** |
| Inches moved (marches + other moves) | 59 v 118 | 119 v 118 | 115 v 116 |
| Charges declared | 4.2 v 5.4 | 4.3 v 5.8 | 4.5 v 5.6 |
| Charges landed in a flank or rear | 1.15 v 2.14 | 1.11 v 2.29 | 1.23 v 2.11 |
| Points won by its own charges, less its chargers lost (by the next round, each unit once) | +39 v +197 | +78 v +160 | **+133 v +66** |
| Points of units lost to shots, war machines and magic | 165 v 77 | 194 v 83 | 185 v 107 |
| Moves the calculation chose, a game | 22.3 | 49.7 | 50.9 |
| ... settled by the tie-break, of those settled by tie-break or points | 82 of 100 | 79 of 100 | 76 of 100 |
| ... of which "nearer to an objective" | 11.6 a game | 28.8 a game | 27.1 a game |

What changed: the new opponent is now **ahead on objectives** (+32) and level on general and standard. **Its own charges now net twice
what the Baseline's do** (+133 v +66; last time it was the other way round). Kills are still -132 a game, and it still loses more to shots
and magic (185 v 107, a 78 VP gap, was 111). It lands fewer charges in a flank or rear (1.23 v 2.11).

**Claimed against came** on 1,201 charges with a price: claimed +77 VP a charge, came +55 by the next round (won 99, lost 44). That is
about 1.4 times too much (last time 2.5 times).

## How often the old opponent still decides (baseline-decides.txt; each decision once, both batches counted the same way)

| Decision left to the Baseline | This batch | A game | newopp4 |
| --- | ---: | ---: | ---: |
| Spells cast or not cast (aimed by the page 729, Enchantment 260, Hex 163, Vortex 127) | 1,279 | 4.4 | 1,471 |
| Dispels of a spell that is not a magic missile, or is still in play | 720 | 2.5 | 737 |

Conveyance spells no longer go to the Baseline (161 last time): the move spells are now the new opponent's own. The code also leaves
these to the Baseline without a line to count them by: spells cast in a fight, Khsar's Incantation, the after-fight choice (follow up,
restrain), a Fanatic's way, an arrival's spot, and any small answer or fight pick its reads do not cover. The Baseline's own turn plan
still runs each Strategy phase for the new opponent's units, and 134 error lines say it "is not made for the new opponent".

## Every error line (errors.txt; all 525 are on the new opponent's side)

166 of 288 games have at least one; **1.8 a game (was 7.8)**.

| Step | Lines | newopp4 | Largest kinds now |
| --- | ---: | ---: | --- |
| Deployment fight read | 151 | (new step) | "its charge reaches him from none of the places tried" (Primal Warherd 14, Razorgor 10, State Troops 9, Doom-Flayer 9 ...) |
| Turn plan | 134 | 210 | the Baseline's turn plan, which is not made for the new opponent |
| Inside Computer rows (shots) | 67 | 294 | wounds in more than one batch 18; not resolved as one batch 15; a die rolled while the spell was read. **20 end in "holds fire"** (was 78) |
| Move | 41 | 416 | no blows; no fight found after the charge; attacks re-aimed after own losses |
| Combat | 31 | 614 | attacks re-aimed after the attacker's own losses; "a fight read would write" |
| Charge | 27 | 233 | attacks re-aimed after own losses; no fight found after the charge; the roll in hand is not on the charge row 2 |
| Reaction | 17 | 341 | holding with attacks re-aimed; combat locked until the next turn; Stand & Shoot fight not read |
| Other | 57 | 54 | inside SpellHeldBack, MissileNotTried, SpellNotCast and OpponentRule rows; spell 6; 1 optional action |

**"A challenge stands with no answer given": 0 lines (was 187 lines in 87 fights).** Deployment drop errors: 0 (was 27).

**Fire & Flee and Counter Charge** no longer write any error line (last time 60 and 20). Neither has been checked on the dice yet.

## Time limits hit

**None** (last time 20). In a sim the new opponent's own time limits are lifted (OWWT_SIMULATE=1), so its moves never depend on how busy
the machine is. The waits below are therefore its full thinking time, uncut.

## Turn times (scripts/turn_times.py; all games ended; time limits lifted in sims, see above)

| Per game round (its own turn plus its reactions) | New opponent | Baseline | newopp4 new opponent |
| --- | ---: | ---: | ---: |
| Average / median | **8.1 s / 7.0 s** | 10.9 s / 9.4 s | 7.8 s / 6.0 s |
| Slowest | 80.2 s | 48.2 s | 253.3 s |
| Over 5 s / over 15 s / over 30 s (of 2,016) | 1,387 / 181 / 14 | 1,492 / 529 / 61 | 1,161 / 244 / 22 |
| Single waits over 5 s / longest | 294 of 38,946 / **44.7 s** | 863 of 32,143 / 25.3 s | 250 / 134.9 s |

The longest single wait was a charge: 44.7 s in round 85 L0214, turn 2 Movement, of which 37.6 s went on "charge put in on the staged
board" (19 times). Its largest parts were moves (4,613 s, 0.39 s a row), magic (2,420 s), deployment drop (2,083 s, was 197 s, now with
the fight reads), picks (2,031 s) and charges (1,287 s, 0.99 s a row, was 1.55). A game took 3.4 minutes (median).

## Games that never ended

**None.** "Sequence contains no elements" did not come back (seq-no-elements.txt: 0 games).

## Every-batch checks (scripts/extra.py, from JOB SPLIT lines; the new opponent's own moves write fewer, so its side reads low)

| | New opponent | Baseline |
| --- | ---: | ---: |
| Picks priced above twice the unit's points | 111 | 413 |
| Units set up twice running without charging | 190 | 268 |

Failed pushes to simulation-data in some parts did no harm: every round's games were packed into the batch folder from the part's own copy.

- **Replays:** WarhammerOldWorldSimulator, branch claude/project-thread-jn1klg, commit acc8854a92 (96 rounds; on the replay page after the next push to main).
- **Archive:** OldWorldSimulations, the same branch, commit ARCHIVE.
