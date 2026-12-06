# Best-priced move alone, on against off: 286 games

**Verdict: no clear gain or loss; the result is within the noise on the plus side.** With best-priced move and one-objective-later on, side A scored **+30 ±50 VP a game** against the same build with both off, which is under one standard error. Hunt on the list was off for both sides, so this measures best-priced move alone.

- **It changes a lot of moves:** 2,605 BEST PRICED MOVE rows, every one a move other than the old job list's first move (about 9 a game). ONE OBJECTIVE LATER changed 190 walks.
- **What it gained:** objectives +17 a game and kills +16. Side A declared 92 more charges and made 109 more contacts.
- **Not as priced** fell from 569 to 508.
- **Thinking time is unchanged:** 8.0 s against 8.0 s for a typical computer turn. The slowest tenth of turns was 0.4 s slower (16.4 against 16.0).
- **Two games stalled and were left out**, both in side A's own turn (see below). The batch has 286 games and 142 whole pairs.

Because the margin is near zero and not negative, the queue goes on as planned with hunt on the list and the lane build, which both sit on top of it.

## Set-up

- **Build:** d0899638 (branch claude/project-thread-ct3lvs) = main 0bda69e1 + best-priced move + one-objective-later + the Move or Shoot price fix + hunt on the list (switched off here). Suite 18,449 passed, 0 failed (build thread). Older heads 6c7a93ec and 1c17c4a5 were retired before the run.
- **Both sides:** the new turn and simple pricing (the 64-name list), hunt-on-the-list off.
- **Side B:** best-priced-move and one-objective-later off. This is the only difference between the sides.
- **Rules off:** 132 a round: 130 for both sides (the 129 plus HUNT ON THE LIST) plus the two for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit d0899638, 3 games, the two switches on side B only, BEST PRICED MOVE rows from side A only, new-turn rows from both sides in every game.
  - Rounds 14 and 62, which part 14 named "new turn mine" and "opponent", were checked by name: both sides wrote CHARGE NOW JOB, HUNT and SET UP rows in all six games.
  - Parts 14 and 23 reported failed pushes to simulation-data. That does not touch the results, which come from each round's batch.tgz on the mount.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. 286 ended at turn 6.
- **Run time:** 22:17 to 23:01 UTC on 12-06. Parts 40 and 47 had not started 25 minutes after the go, so I played them in my container.

## Margin

| | VP a game |
|---|---|
| Best-priced move + one-objective-later on (A) against off (B) | **+30 ±50** |
| Pairs better / worse / even | 72 / 70 / 0 |
| Games won by A / lost | 141 / 145 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 732 | 716 | +16 |
| Objectives | 590 | 573 | +17 |
| General and Battle Standard | 41 | 38 | +3 |

## The rows (side A)

| Row | Rows | CHANGED |
|---|---|---|
| BEST PRICED MOVE | 2,605 | 2,605 |
| ONE OBJECTIVE LATER | 190 | 190 |

Examples: "+67.5 VP v +0.0 VP instead of its job's first move"; ONE OBJECTIVE LATER: "the special feature in 1 more turn, ~195 VP less the ~30 VP of the objective it stands on, given up".

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,599 | 1,507 |
| Made contact | 1,152 | 1,043 |
| Hunts | 2,181 | 2,256 |
| Hunts that came off (charged that target the next turn) | 473 | 437 |
| NOT AS PRICED lines | 508 | 569 |
| **Standing count:** set up twice running without charging | 261 (0.91 a game) | 299 (1.04) |
| **Standing count:** picks priced above twice the unit's own points | 728 (2.53 a game) | 610 (2.12) |
| **Standing count:** a later job would have paid more | not countable | |

Picks priced above twice the unit's points rose by about 120 on side A. Best-priced move picks the dearest move, so more dear picks are expected; whether they were right was not looked at.

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 8.0 | 8.0 |
| A computer turn, 90th of 100 | 16.4 | 16.0 |
| Median plan | 1.3 | 1.3 |
| Plan seconds a game, median | 8.3 | 8.7 |

## The two stalled games (both side A's own turn)

- **Round 34, L1932, turn 5, Mine (side A) Movement:** "This accidental contact has already been answered" when the computer answered "Join the combat" (Orc Boar Boys' charge on Skin Wolves, with Chaos Warhounds nudged away).
- **Round 47, L2227, turn 2, Mine (side A) Combat:** the computer found no next step in its Combat phase after Skeleton Horse Archers 1 overran into a wood (sim bug S-900034, marked fixed 2026-11-16, seen again).

Whether best-priced move caused either was not looked at. Both go into the bug list through the findings.

## What is not checked

- **Whether the 2,605 changed moves were better moves one by one.** Morten asked (Q99) to look into every case where best differed from his pick; that is the best-move thread's work, not this batch's.
- **The extra 118 dear picks** on side A.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/bestmove-288-2026-12-06/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, bestmove-output.txt, trial.md, start-message.txt and scripts/ (rows.py counts the rows; check_rounds.py takes the two switches).
- **Replays:** branch claude/project-thread-jn1klg commit f76a0ffc16 (bp-* folders, all 288 games including the two stalled ones, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch.
