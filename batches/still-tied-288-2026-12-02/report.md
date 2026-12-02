# Hunt still tied, on against off: 288 games

**Verdict: no clear difference.** Turning on "hunt still tied" scored **+19 ±30 VP a game** against the same opponent with it off. That is within the noise.

- The rule wrote 485 rows in 288 games (about 1.7 a game). In 175 of them it CHANGED the pick; in 310 it kept the same pick.
- 77 of the 144 pairs came out exactly even over both seats. Side A was better in 36 pairs and worse in 31.

## Set-up

- **Build:** d015ba63 (branch claude/project-thread-dkte66). It is tonight's main (steps 1-4, his answer by points, fights by scoring steps) plus the hunt-still-tied rule. The full suite on this build passed (18,234 passed, 0 failed).
- **Both sides:** the new turn, simple pricing (the 64-name list), and his answer by points ON.
- **Side B:** hunt-still-tied off. This is the only difference between the sides.
- **Rules off:** every round's file names 130 rules: 129 for both sides, plus HUNT STILL TIED for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96). All 96 rounds carry commit d015ba63. I checked this for every round.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Trial game first** (L0102 seed 1): side A's hunt lines carried the "still tied" figure; side B's had none.
- **Run time:** 18:28 to 19:00 UTC. Parts 20-48 started at 18:43, because of the thread message limit.

## Margin

| | VP a game |
|---|---|
| Hunt still tied on (A) against off (B) | **+19 ±30** |
| Pairs better / worse / even | 36 / 31 / 77 |
| Games won by A / lost | 151 / 137 |

## The rule's rows

| | A (on) | B (off) |
|---|---|---|
| HUNT STILL TIED rows | 485 | 0 |
| of which CHANGED / SAME | 175 / 310 | |
| HUNT STRUCK FIRST rows | 1,090 | 837 |
| Hunts made (HUNT rows) | 2,110 | 2,111 |
| Hunter charged that target next turn | 405 | 413 |
| SET UP rows / charged next turn | 203 / 57 | 211 / 54 |

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,510 | 1,522 |
| Made contact | 1,092 | 1,103 |
| Fell short | 119 | 124 |
| Baggage trains destroyed | 35 | 35 |
| **Standing count:** set up twice running without charging | 263 (0.91 a game) | 275 (0.95) |
| **Standing count:** picks priced above twice the unit's own points | 691 (2.40 a game) | 691 (2.40) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| Median plan | 1.0 | 1.0 |
| Slowest plan in a game, median | 2.2 | 2.2 |
| Plan seconds a game, median | 7.1 | 7.1 |

## What is not checked

- **How often his units charged to stop a hunt** (the rule's second half) was not counted on its own.
- **"A later job would have paid more"** cannot be counted from the rows.
- **I did not read the sim findings, and no game was looked at by eye.**

## Where things are

- **Folder:** /mnt/project-files/still-tied-288-2026-12-02/. It holds merge-output.txt, extra-output.txt, extra-per-game.json, trial.md and scripts/.
- **Replays:** branch claude/project-thread-jn1klg, commit 5091bd40c3 (st-* folders, now the batch on the site list).
- **Archive:** OldWorldSimulations, see below.
