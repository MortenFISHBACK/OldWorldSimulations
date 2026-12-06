# Escape both ways, on against off: 288 games

**Verdict: a small loss, from very few choices.** With escape both ways on, side A scored **-26 ±13 VP a game** against the same build with it off. That is about 2 standard errors.

- The rule turned only **11 choices in 288 games**, and all 11 went from hold to flee. Of 144 pairs, 121 came out exactly even: 7 better, 16 worse.
- With so few choices changed, the standard error is small, and 23 pairs carry the whole margin. Treat the loss as a sign, not a size.
- ESCAPE BOTH WAYS wrote 756 rows on side A. 745 of them kept the choice the old sum made.
- Thinking time is unchanged: 8.0 s for a typical computer turn on both sides.

## Set-up

- **Build:** 7f8ef70c (branch claude/project-thread-h6ys1q), from main 0bda69e1. Suite: all pass after the four test adjustments in the hand-over (build thread).
- **Both sides:** the new turn and simple pricing (the 64-name list).
- **Side B:** escape-both-ways off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus ESCAPE BOTH WAYS for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit 7f8ef70c, 3 games, the switch on side B only, ESCAPE BOTH WAYS rows from side A only, new-turn rows from both sides in every game.
  - Rounds 14 and 62, which part 14 named "new turn mine" and "opponent", were checked by name: both sides wrote CHARGE NOW JOB, HUNT and SET UP rows in all six games.
  - Parts 14, 17 and 44 reported failed pushes to simulation-data. That does not touch the results, which come from each round's batch.tgz on the mount.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 19:00 to 20:35 UTC on 12-06. Parts 45-47 had not started by 20:20. Parts 45 and 46 were asked again, and part 47 played in my container.

## Margin

| | VP a game |
|---|---|
| Escape both ways on (A) against off (B) | **-26 ±13** |
| Pairs better / worse / even | 7 / 16 / 121 |
| Games won by A / even / lost | 140 / 1 / 147 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 726 | 736 | -10 |
| Objectives | 583 | 597 | -15 |
| General and Battle Standard | 40 | 42 | -2 |

## The rows (side A)

| | Count |
|---|---|
| ESCAPE BOTH WAYS rows | 756 |
| CHANGED (a hold or flee choice turned) | 11 |
| of them, hold turned to flee | 11 |

In the CHANGED rows the two figures were close. Fleeing beat holding by 0.7 to 11.4 VP, for example "holding loses ~131.2 VP, fleeing ~129 VP".

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,527 | 1,546 |
| Made contact | 1,093 | 1,108 |
| **Standing count:** set up twice running without charging | 267 (0.93 a game) | 268 (0.93) |
| **Standing count:** picks priced above twice the unit's own points | 615 (2.14 a game) | 604 (2.10) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 8.0 | 8.0 |
| A computer turn, 90th of 100 | 16.6 | 16.9 |
| Median plan | 1.3 | 1.3 |
| Plan seconds a game, median | 8.6 | 8.7 |

## What is not checked

- **What happened after the 11 flees.** I did not look at whether the units rallied, were run down, or how the game parted from there. The 23 pairs that differ are the place to look.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/escape-288-2026-12-06/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, escape-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg (eb-* folders), commit to follow.
- **Archive:** OldWorldSimulations, the same branch, commit to follow.
