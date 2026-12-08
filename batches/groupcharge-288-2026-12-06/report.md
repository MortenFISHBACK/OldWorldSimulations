# Group charge price, on against off: 287 games

**Verdict: no measurable effect on the score, and the turn is a little slower.** With the group charge price on, side A scored **-4 ±26 VP a game** against the same build with it off, which is well under one standard error. A typical computer turn took **0.3 s longer** (7.9 s against 7.6 s).

- **It changes a fair number of picks:** GROUP CHARGE PRICE wrote 1,516 rows on side A and turned the pick in 379 (about 1.3 a game). 68 of the 143 pairs came out exactly even.
- **Units that set up twice running without charging** fell from 268 to 225. That is the count this fix was aimed at; the score did not move with it.
- **Charges and contacts are level:** 1,545 against 1,539 declared, 1,105 against 1,090 in contact.
- **One game stalled and was left out:** round 7, L1131, in side B's turn. The batch has 287 games and 143 whole pairs.

## Set-up

- **Build:** b91debf4 (branch claude/project-thread-7p0en9), on main 0bda69e1. Suite 18,441 passed plus one list test fixed (build thread).
- **Both sides:** the new turn and simple pricing (the 64-name list). The price is off by default, so every part ran with OWWT_GROUP_CHARGE_PRICE=on.
- **Side B:** group-charge-price off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus GROUP CHARGE PRICE for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit b91debf4, 3 games, the switch on side B only, GROUP CHARGE PRICE rows from side A only, new-turn rows from both sides in every game. The trial game wrote no row, so the first 12 rounds were also checked early: 118 rows, all from side A.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. 287 ended at turn 6.
- **Run time:** 00:46 to 01:03 UTC on 12-07. Every part started.

## Margin

| | VP a game |
|---|---|
| Group charge price on (A) against off (B) | **-4 ±26** |
| Pairs better / worse / even | 39 / 36 / 68 |
| Games won by A / even / lost | 149 / 1 / 137 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 735 | 724 | +11 |
| Objectives | 570 | 588 | -17 |
| General and Battle Standard | 43 | 40 | +2 |

## The rows (side A)

| | Count |
|---|---|
| GROUP CHARGE PRICE rows | 1,516 |
| CHANGED | 379 |

Example: "close in to charge Ironguts next turn, CHANGED: -3.9 VP v -17.4 VP instead of advance on Razorgor 1".

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,545 | 1,539 |
| Made contact | 1,105 | 1,090 |
| Hunts that came off (charged that target the next turn) | 449 | 441 |
| Set-ups | 249 | 251 |
| NOT AS PRICED lines | 534 | 535 |
| **Standing count:** set up twice running without charging | 225 (0.78 a game) | 268 (0.93) |
| **Standing count:** picks priced above twice the unit's own points | 588 (2.04 a game) | 609 (2.11) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

The build thread measured the turn plan at 7.0 s against 9.0 s in one game, so this is counted in more detail. Each side played 2,015 computer turns.

| | A (on) | B (off) |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 7.9 | 7.6 |
| A computer turn, mean | 8.7 | 8.5 |
| A computer turn, 90th of 100 | 16.4 | 16.0 |
| A computer turn, 99th of 100 | 30.0 | 28.8 |
| Slowest turn | 112.8 | 79.6 |
| Median plan | 1.4 | 1.2 |
| Plan seconds a game, median | 9.2 | 8.3 |
| Total thinking time, all turns | 4.88 h | 4.75 h |

The 698 side-A turns that wrote a GROUP CHARGE PRICE row took a median 10.0 s (mean 11.3 s). So the cost falls on the turns where the price is worked, as expected, and adds about 3% to the whole batch.

## The stalled game

Round 7, L1131, turn 5, Opponent (side B, group charge price off) Movement: "The computer could not go on (turn:12148)". Sim bug S-fc1f59. This is the third batch tonight with this stall, each time on the side without the switch under test, so it is not this build's.

## What is not checked

- **Why fewer set-ups without a charge did not turn into points.**
- **The 112.8 s turn on side A.** Which unit and which step took the time was not looked at.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/groupcharge-288-2026-12-06/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, groupcharge-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg commit de7ad9eaa0 (gc-* folders, all 288 games, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch, commit 83158fe.
