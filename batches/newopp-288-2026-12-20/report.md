# New opponent (design B) v Baseline, 288 games (branch claude/project-thread-o2wh81 at 7d31e0b1, 21 December 2026)

**Verdict: the new opponent is clearly worse. It loses by -718 ±54 VP a game** (258 ended games, 115 pairs). It won 69 games by margin
and lost 189. Of the 115 pairs, it did better in 13 and worse in 102. **30 games never ended**: 29 of the stops were on the new opponent's
side, 26 of them one crash in its moves (below).

Side A = the new opponent (OWWT_NEW_OPPONENT on side A's army: Mine in rounds 1-48, Opponent in rounds 49-96). Side B = the Baseline.
Both sides play the new turn with the test site's simple pricing: 64 names, which expand to the site's 128 rule tags, identical to the
14 December baseline. No one-side switches. 144 pairs of danger-h2h-2026-11-20, seed 1, scenario mix, both ways = 96 rounds of 3.
All 96 rounds were checked (scripts/check_newopp.py): right commit, 3 games, no @ rule, and new-opponent lines only on side A.

## Result (VP a game, 258 ended games)

| | New opponent | Baseline | New - Baseline |
| --- | ---: | ---: | ---: |
| Margin (pairs) | | | **-718 ±54** |
| Kills | 391 | 787 | -396 |
| Objectives | 459 | 687 | -228 |
| Leaders | 23 | 48 | -26 |
| Points lost | 750 | 360 | +389 |
| Charges declared / in contact (all games) | 767 / 489 | 1,528 / 1,133 | |

It charges half as often as the Baseline, and most of the gap is kills.

## Where it fell back on the Baseline (side A, 288 games; fallbacks-by-kind.txt)

| Kind | Fell back | Main reasons |
| --- | ---: | --- |
| Charge | 1,073 charges not declared because "the calculation could not read the charge" (1,386 of its 2,427 charge questions had an option it could not read) | Stomp Attacks, where its attacks go once a model fell: 568; no charge makes contact: 71; a unit choice the read does not answer: 52; Tree Whack refused: 44; an item re-roll pool: about 70 |
| Reaction | 745 of 907 reactions went to the Baseline | could not read holding: 576; Fire & Flee: 60; redirected charge: 57; Counter Charge: 25; forced flee: 22 |
| Spell | 1,407 casts by the Baseline | a spell aimed by the page: 703; Conveyance: 304; Enchantment: 247; Hex: 153 |
| Shot | 482 shots it could not read, plus 251 passed on in Shooting | no To Hit roll in the read, wounds not resolved as one batch, a die rolled during the read, Slow Reload; passed on: Vortex 136, spell aimed by the page 35 |
| War machine / breath | 52 could not be read | |
| Move | 9,639 moves by the calculation; 22 could not be read, 6 passed on | |

Still answered by the Baseline in every game (the PassedOn list): deployment, Vanguard, combat rounds, dispel, facing, Evasive, reserve
moves, turn objectives and the other small questions.

## Thinking time

**On this head the new opponent's own decisions write no THINKING TIME rows**, so its turn times cannot be read from these games. Rows
only cover what it still passes to the Baseline: 4.1 s a game round on average (slowest 24.9 s, 627 of 1,953 rounds over 5 s), against
the Baseline side's full 10.6 s (slowest 50.4 s, 1,429 of 1,940 over 5 s). Games took 3.8 minutes median (both sides together). Head
9584f95c adds the rows; see "Stopped games played again" below.

## Games that never ended (stopped-games.txt; each one is filed as its own sim bug)

| Stop | Games | Side |
| --- | ---: | --- |
| "An item with the same key has already been added. Key: 0" in its own Movement phase (turns 2-6) | 26 | new opponent |
| OutOfMemoryException in Shooting (round 3 L0508 t2, round 28 L0533 t1, round 39 L0520 t3) | 3 | new opponent |
| "Sequence contains no elements" in Shooting (round 35 L2433 t5) | 1 | Baseline |

The build thread found the cause of the duplicate key (an unnumbered fighter joining a read fight) and fixed it on 9584f95c. The
out-of-memory stops are not traced yet.

## Every-batch checks (scripts/extra.py; counted from JOB SPLIT lines, which the new opponent's own moves do not write, so its side reads low)

| | New opponent | Baseline |
| --- | ---: | ---: |
| Picks priced above twice the unit's points | 156 | 441 |
| Units set up twice running without charging | 412 | 258 |
- **Replays:** WarhammerOldWorldSimulator, branch claude/project-thread-jn1klg, commit 2aaa1868ab (96 rounds; on the replay page after the next push to main).
- **Archive:** OldWorldSimulations, the same branch, commit da27419.

## Stopped games played again on 9584f95c (the fix head; replay-9584f95c/, played in the owner's container, not part of the margin above)

The 29 games that stopped on the new opponent's side were played again (same pairs, sides and settings):
- **All 26 duplicate-key games now end.** The new opponent won 4 of them; its average margin in them was -973 VP, which is in line with the batch.
- **The 3 out-of-memory games stop again**, in the same place (its own Shooting: L0508 t2, L0533 t1, L0520 t3; S-2fc37d, S-d58e32, S-382d9c). Still not traced.

**Turn times on 9584f95c** (now that its own decisions write THINKING TIME rows; 26 ended games, 182 game rounds, the new opponent's side):

| | New opponent |
| --- | ---: |
| Thinking per game round, average / median | 13.9 s / 11.2 s |
| Slowest game round | 62.5 s |
| Game rounds over 5 s / over 15 s / over 30 s | 137 / 65 / 16 of 182 |
| Largest parts (all 29 games) | moves 1,071 s (482 rows, 2.2 s each), shooting 1,072 s (334 rows, 3.2 s each), charges 456 s (125 rows, 3.7 s each), turn plan 390 s |

A game round covers its own player turn plus its reactions in his turn. For comparison, the Baseline side in the main batch: 10.6 s
average, 9.6 s median. These are the stopped games only (26 of them), not a sample of all pairs.
