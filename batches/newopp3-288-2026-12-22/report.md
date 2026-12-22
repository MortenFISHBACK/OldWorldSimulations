# New opponent v Baseline, third time, 288 games (o2wh81 at 00a8f649: unread charges read, Q607; 22 December 2026)

**Verdict: about the same as last time, still clearly worse: -542 ±50 VP a game** (287 ended games, 143 pairs), against **-563 ±45**
on ca728363 and **-718 ±54** on 7d31e0b1. The 21 VP gain is well inside the noise. The new opponent won 87 games by margin and lost 200.
Of the 143 pairs it did better in 24 and worse in 119. One game never ended, on the Baseline's side (below).

Setup as in the last two batches: side A = the new opponent (OWWT_NEW_OPPONENT on Mine in rounds 1-48 and on Opponent in rounds 49-96),
side B = the Baseline. Both sides play the new turn with the site's simple pricing (128 tags). The same 144 pairs, seed 1, scenario mix.
Build 00a8f649 = fec6f30f (Q607: the unread charge kinds read) plus the joined-characters move fix. 92 of 96 rounds pass the check in
full; the other 4 each have a game where the Baseline wrote none of its charge or hunt rows (it played the new turn there, PRICE PARTS
rows), as in both earlier batches.

## Against the last two batches (VP a game, ended games)

| | Batch 1 (7d31e0b1) | Batch 2 (ca728363) | This batch (00a8f649) |
| --- | ---: | ---: | ---: |
| Margin, new opponent - Baseline | -718 ±54 | -563 ±45 | **-542 ±50** |
| New opponent kills / Baseline kills | 391 / 787 | 454 / 785 | 478 / 791 |
| New opponent objectives / Baseline objectives | 459 / 687 | 470 / 678 | 468 / 670 |
| Charges declared, new opponent / Baseline | 767 / 1,528 | 1,044 / 1,572 | **1,213** / 1,546 |
| In contact, new opponent / Baseline | 489 / 1,133 | 684 / 1,138 | 776 / 1,155 |
| Charges refused as unread | 1,190 | 450 | **121** |
| Games that never ended | 30 | 4 | 1 |

The new opponent now declares 1,213 charges (Baseline 1,546) and gets 776 into contact (Baseline 1,155). The extra charges did not move
the margin: kills went up 24 VP a game, objectives stayed level.

## Charge refusals that remain (121, all on the new opponent; charge-refusals.txt)

| Kind | Refusals | Last batch |
| --- | ---: | ---: |
| An item re-roll pool on a blow whose wound step changes once a unit fell (Master Mage, Prince, Archers, Warhawk Riders...) | 52 | 159 |
| The turn's time for charges ran out | 15 | (new) |
| Troll Vomit: where its attacks go once a model fell | 15 | in "hits not held" 109 |
| The result step rolls a die (Grand Banner of Superiority) | 13 | (new) |
| Stomp Attacks: hits shared between enemies, or re-aimed after own losses | 8 | 73 |
| The game refused the read (it would have written a Panic test and a deployment change) | 5 | 7 |
| Impact Hits, count not handed over | 3 | in "hits not held" |
| Other (an item re-roll grant for one strike, ...) | 10 | 74 |

Besides these, 93 charges were reported as failed because they cannot reach even with two 6s (97 last time); those are not refusals.
**Planning and saving:** the 5 "game refused" refusals are the guard stopping a read that would have saved a Panic test and a deployment
change; nothing was saved in those reads.

## "Sequence contains no elements" (the fall-back/give-ground fault, 514 round 2, 537 turn 6 Kroxigor)

**It does not show anywhere in this batch:** 0 games, 0 game reports, 0 log lines, on either side (scripts/seq_no_elements.py,
seq-no-elements.txt; also a plain text search of every file of the 96 rounds). Last batch it stopped one Baseline game (round 35 L2433,
S-cdce70); that game ended this time.

## Other fallbacks on the new opponent (fallbacks-by-kind.txt; last batch in brackets)

| Kind | Fell back |
| --- | --- |
| Reaction | 312 (479): could not read holding 154, redirected charge 61, Fire & Flee 52, forced flee 21, Counter Charge 20 |
| Spell | 1,447 (1,449): a spell aimed by the page 733, Conveyance 309, Enchantment 257, Hex 148 |
| Shot | 480 could not be read (479); 267 passed on in Shooting (282): Vortex 136, spell aimed by the page 45 |
| War machine / breath | 45 could not be read (54) |
| Move | 11,490 by the calculation (10,909) |

## Turn times (ended games; turn-times.txt)

| Per game round (its own turn plus its reactions) | New opponent | Baseline |
| --- | ---: | ---: |
| Average / median | 16.6 s / 14.1 s (was 14.8 / 12.3) | 11.5 s / 10.2 s (was 10.4 / 9.5) |
| Slowest | 140.2 s | 59.6 s |
| Over 5 s / over 15 s / over 30 s (of 2,009) | 1,485 / 950 / 342 | 1,505 / 597 / 61 |

The Baseline is unchanged code and also ran about 1 s slower, so part of the rise is the machines. The new opponent's own rise is about
1.8 s a game round, most of it charges: 8,799 s over 1,293 charge questions, 6.8 s each (was 5.8 s), now that more charges are read in
full. Moves 12,943 s (2.8 s a unit), turn plan 4,509 s. 15 charge refusals are the turn's time for charges running out.

## The game that never ended

| Game | Stop | Side |
| --- | --- | --- |
| round 78 L1030 t6 Movement | TIMEOUT: "Jade Lancers (Ruby Ring of Ruin) cannot turn there: there is no room for the character beside its front rank" (S-fc1f59, known) | Baseline |

## Every-batch checks (scripts/extra.py, counted from JOB SPLIT lines; the new opponent's own moves write fewer of them, so its side reads low)

| | New opponent | Baseline |
| --- | ---: | ---: |
| Picks priced above twice the unit's points | 173 | 435 |
| Units set up twice running without charging | 391 | 273 |

- **Replays:** WarhammerOldWorldSimulator, branch claude/project-thread-jn1klg, commit c476ade4b6 (96 rounds; on the replay page after the next push to main).
- **Archive:** OldWorldSimulations, the same branch, commit 7c3cd97.
