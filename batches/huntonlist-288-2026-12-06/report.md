# Hunt on the list, on against off: 287 games

**Verdict: a likely loss, about 1.9 standard errors.** With hunt on the list on, side A scored **-100 ±52 VP a game** against the same build with it off. Both sides had best-priced move on. Most of the loss is objectives (-70 a game).

- **It drops most hunts.** HUNT ON THE LIST wrote 2,555 rows on side A. In 1,524 the list's move beat the hunt and the hunt was not made, and in 170 a set-up was not made. Hunts fell from 2,339 to 791, and hunts that came off from 467 to 168.
- **Baggage trains:** side A destroyed 14 enemy trains (3,500 VP) against side B's 38 (9,500 VP). That is about 21 VP a game of the loss. Hunts on a train are among those dropped.
- **Not as priced** fell from 587 to 191, because far fewer hunts were priced.
- **Thinking time is unchanged:** 7.8 s against 7.7 s for a typical computer turn.
- **One game stalled and was left out:** round 90, L1034, in side B's turn. The batch has 287 games and 143 whole pairs.

## Set-up

- **Build:** d0899638 (branch claude/project-thread-ct3lvs), the same head as the best-priced move batch. Suite 18,449 passed, 0 failed (build thread).
- **Both sides:** the new turn, simple pricing (the 64-name list), best-priced move and one-objective-later on.
- **Side B:** hunt-on-the-list off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus HUNT ON THE LIST for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit d0899638, 3 games, the switch on side B only, HUNT ON THE LIST rows from side A only, new-turn rows from both sides in every game. BEST PRICED MOVE rows came from both sides (2,768 and 2,710).
- **Games:** the same 144 pairs, seats and seeds as earlier batches. 287 ended at turn 6.
- **Run time:** 23:40 on 12-06 to 23:56 UTC. Every part started.

## Margin

| | VP a game |
|---|---|
| Hunt on the list on (A) against off (B) | **-100 ±52** |
| Pairs better / worse / even | 62 / 81 / 0 |
| Games won by A / lost | 140 / 147 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 695 | 722 | -27 |
| Objectives | 537 | 607 | -70 |
| General and Battle Standard | 39 | 40 | -1 |

| Objective points scored (whole batch) | A | B |
|---|---|---|
| Baggage trains destroyed | 3,500 (14) | 9,500 (38) |
| Strategic locations | 46,140 | 49,590 |
| Hills | 13,500 | 11,300 |

## The rows (side A)

| | Count |
|---|---|
| HUNT ON THE LIST rows | 2,555 |
| the hunt is not made (list's move priced higher) | 1,524 |
| the set-up is not made | 170 |
| hunt or set-up kept | 874 |

Example: "+106.6 VP for the list's move v +82.1 VP for the hunt's spot by the same price: the hunt is not made (instead of hunt Razorgor 3)".

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,465 | 1,504 |
| Made contact | 1,050 | 1,070 |
| Hunts | 791 | 2,339 |
| Hunts that came off (charged that target the next turn) | 168 | 467 |
| Set-ups | 83 | 269 |
| NOT AS PRICED lines | 191 | 587 |
| **Standing count:** set up twice running without charging | 305 (1.06 a game) | 283 (0.98) |
| **Standing count:** picks priced above twice the unit's own points | 738 (2.56 a game) | 700 (2.43) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 7.8 | 7.7 |
| A computer turn, 90th of 100 | 16.3 | 16.6 |
| Median plan | 1.2 | 1.2 |
| Plan seconds a game, median | 8.3 | 8.3 |

## The stalled game

Round 90, L1034, turn 4, Mine (side B, hunt on the list off) Movement: "The computer could not go on (turn:12137)". Sim bug S-fc1f59, new.

## What is not checked

- **Why the list's move wins so often.** The build thread warned that the hunt's sum and the list's price disagree hugely (its example: the General in round 1, +51.9 against -71.1), untraced. This batch suggests the list's price undervalues hunts, baggage raids most clearly, but no row was traced.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/huntonlist-288-2026-12-06/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, huntonlist-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg commit 2477bec2dc (hl-* folders, all 288 games including the stalled one, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch.
