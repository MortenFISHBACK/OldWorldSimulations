# New opponent v Baseline again, 288 games (o2wh81 at ca728363: unread charges fixed, Q606=2; 21 December 2026)

**Verdict: still clearly worse, but less so: -563 ±45 VP a game** (284 ended games, 140 pairs), against **-718 ±54** on 7d31e0b1. The gain
is about 155 VP a game, roughly 2.3 times the combined noise. The new opponent won 85 games by margin and lost 199. Of the 140 pairs it
did better in 20 and worse in 120. 4 games never ended (below).

Setup as in the last batch (newopp-288-2026-12-20): side A = the new opponent (OWWT_NEW_OPPONENT on Mine in rounds 1-48 and on Opponent
in rounds 49-96), side B = the Baseline. Both sides play the new turn with the site's simple pricing (128 tags). The same 144 pairs, seed
1, scenario mix. 91 of 96 rounds pass the check in full. The other 5 each have a game where the Baseline wrote none of its charge or hunt
rows; it played the new turn there (PRICE PARTS rows), as in the last batch.

## Against the last batch (VP a game, ended games)

| | Last batch (7d31e0b1) | This batch (ca728363) |
| --- | ---: | ---: |
| Margin, new opponent - Baseline | -718 ±54 | **-563 ±45** |
| New opponent kills / Baseline kills | 391 / 787 | 454 / 785 |
| New opponent objectives / Baseline objectives | 459 / 687 | 470 / 678 |
| Charges declared, new opponent / Baseline | 767 / 1,528 | **1,044** / 1,572 |
| In contact, new opponent / Baseline | 489 / 1,133 | 684 / 1,138 |
| Charges refused as unread (all games) | 1,190 | **450** |
| Games that never ended | 30 | 4 |

## Charge refusals that remain (450; charge-refusals.txt)

| Kind | Refusals |
| --- | ---: |
| An item re-roll pool (Impact Hits, BSB and lords' items) | 159 |
| Hits the read does not hold (CombatAttack: Kroxigor, Saurus Oldblood, Troll Vomit, Slashing Talons, Wicked Claws ...) | 109 |
| Stomp Attacks from several models | 65 |
| A unit choice the read does not answer | 51 |
| No fight found after the charge | 28 |
| Stomp Attacks, other | 8 |
| The game refused the read | 7 |
| Other | 23 |

The 97 charges that cannot reach are now reported as failed charges ("cannot reach it, even with two 6s") instead of unread. Item re-roll
pools (159 here) and the fix for the 3 out-of-memory stops are on the newer head 3aa64cf9, kept for the next batch.

**Note from the build thread:** one of Morten's 14 fights, game 514 round 2, is now read but falls OUTSIDE the dice. The calculation says
it wins 144, against 230 in plays. The read leaves out friends' Panic with joined characters and pursuit of a unit falling back, so that
charge is under-rated, not over-rated.

## Other fallbacks on the Baseline (side A; fallbacks-by-kind.txt; last batch in brackets)

| Kind | Fell back |
| --- | --- |
| Reaction | 479 (745): could not read holding 296, redirected charge 71, Fire & Flee 60, Counter Charge 25, forced flee 23 |
| Spell | 1,449 (1,407): a spell aimed by the page 728, Conveyance 306, Enchantment 261, Hex 154 |
| Shot | 479 could not be read (482); 282 passed on in Shooting (251): Vortex 147, spell aimed by the page 43 |
| War machine / breath | 54 could not be read (52) |
| Move | 10,909 by the calculation (9,639) |

## Turn times (ended games; THINKING TIME rows now cover its own decisions; turn-times.txt)

| Per game round (its own turn plus its reactions) | New opponent | Baseline |
| --- | ---: | ---: |
| Average / median | 14.8 s / 12.3 s | 10.4 s / 9.5 s |
| Slowest | 128.0 s | 53.6 s |
| Over 5 s / over 15 s / over 30 s (of 1,988) | 1,422 / 836 / 239 | 1,452 / 493 / 34 |

The new opponent's largest parts: moves 11,817 s (2.6 s a unit), charges 7,329 s (5.8 s a charge question), turn plan 4,066 s.

## Games that never ended

| Game | Stop | Side |
| --- | --- | --- |
| round 3 L0508 t2, round 28 L0533 t1, round 39 L0520 t3 | OutOfMemoryException in its own Shooting (S-2fc37d, S-d58e32, S-382d9c; fixed on 3aa64cf9) | new opponent |
| round 35 L2433 t5 | "Sequence contains no elements" in Shooting (S-cdce70) | Baseline |

The duplicate-key crash of the last batch (26 games) did not come back.

## Every-batch checks (scripts/extra.py, counted from JOB SPLIT lines; the new opponent's own moves write fewer of them, so its side reads low)

| | New opponent | Baseline |
| --- | ---: | ---: |
| Picks priced above twice the unit's points | 174 | 452 |
| Units set up twice running without charging | 387 | 276 |
- **Replays:** WarhammerOldWorldSimulator, branch claude/project-thread-jn1klg, commit bc85ff94fa (96 rounds; on the replay page after the next push to main).
