# Lane to the dearer move, on against off: 288 games

**Verdict: no measurable effect.** With lane to the dearer move on, side A scored **+1 ±46 VP a game** against the same build with it off. Both sides had best-priced move on and hunt on the list off.

- **It settles many lane clashes:** LANE TO THE DEARER MOVE wrote 1,248 rows on side A (about 4 a game), each one a friend giving way to a dearer move.
- **It also adds best-priced moves:** BEST PRICED MOVE rows were 3,852 on side A against 2,719 on side B. The build thread named this: with the switch on, a unit left with no serving move now gets its best-priced move.
- **Charges declared** rose from 1,533 to 1,575; contacts were level (1,103 against 1,095).
- **Thinking time is unchanged:** 7.7 s against 8.1 s for a typical computer turn.

## Set-up

- **Build:** 5c99c4f9 (branch claude/project-thread-3wihe7), which includes best-priced move at d0899638. Suite 18,453 passed, 0 failed (build thread).
- **Both sides:** the new turn, simple pricing (the 64-name list), best-priced move and one-objective-later on, hunt on the list off.
- **Side B:** lane-to-the-dearer-move off. This is the only difference between the sides.
- **Rules off:** 131 a round: 130 for both sides (the 129 plus HUNT ON THE LIST) plus LANE TO THE DEARER MOVE for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit 5c99c4f9, 3 games, the switch on side B only, LANE TO THE DEARER MOVE rows from side A only, new-turn rows from both sides in every game. The trial game wrote no lane row, so the first 12 rounds were checked early: rows in every one, all from side A.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 01:16 to 01:32 UTC on 12-07. Every part started. (The merge was late: I missed the batch's end, and merged at 06:00.)

## Margin

| | VP a game |
|---|---|
| Lane to the dearer move on (A) against off (B) | **+1 ±46** |
| Pairs better / worse / even | 76 / 67 / 1 |
| Games won by A / even / lost | 147 / 1 / 140 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 728 | 715 | +13 |
| Objectives | 561 | 573 | -12 |
| General and Battle Standard | 40 | 41 | -1 |

## The rows

| | A (on) | B (off) |
|---|---|---|
| LANE TO THE DEARER MOVE rows (all CHANGED) | 1,248 | 0 |
| BEST PRICED MOVE rows (all CHANGED) | 3,852 | 2,719 |

Example: "Primal Warherd gives way: this move ~96.2 VP, ~101.6 VP more than its best clear of that friend; Primal Warherd gives up ~84.6 VP".

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,575 | 1,533 |
| Made contact | 1,103 | 1,095 |
| Hunts that came off (charged that target the next turn) | 439 | 438 |
| NOT AS PRICED lines | 553 | 534 |
| **Standing count:** set up twice running without charging | 296 (1.03 a game) | 304 (1.06) |
| **Standing count:** picks priced above twice the unit's own points | 790 (2.74 a game) | 748 (2.60) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 7.7 | 8.1 |
| A computer turn, 90th of 100 | 16.0 | 15.9 |
| Median plan | 1.3 | 1.3 |
| Plan seconds a game, median | 8.5 | 8.4 |

## What is not checked

- **Whether the friend that gave way did well afterwards.** The row says what it gave up by the price; what happened next was not followed.
- **The extra 1,133 best-priced moves** from units with no serving move left: whether they helped or hurt was not separated from the lane effect.
- **Lines of fire** are not covered by the build (its note 67).
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/lanes-288-2026-12-07/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, lanes-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg commit d55a5d4491 (ln-* folders, all 288 games, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch, commit 990d4d9.
