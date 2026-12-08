# Blows past the duel, on against off: 288 games

**Verdict: no measurable effect, because the rule rarely acts.** With blows past the duel on, side A scored **+2 ±24 VP a game** against the same build with it off. The rule changed **5 picks in 288 games**.

- **BLOWS PAST THE DUEL** wrote 53 rows on side A (about one in every five games) and turned the pick in 5. Where it did, the gap was large, for example "the fight ~109.3 VP with the blows past the duel, ~-20 VP split as before".
- **99 of 144 pairs came out exactly even**; 21 better, 24 worse.
- **Thinking time is unchanged:** 8.7 s for a typical computer turn on both sides.

## Set-up

- **Build:** d12cb81c (branch claude/project-thread-58reic-duel) = main 0bda69e1 + the Unstable fix + blows past the duel (Q125). Suite 18,445 passed, 0 failed (build thread).
- **Both sides:** the new turn and simple pricing (the 64-name list).
- **Side B:** blows-past-the-duel off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus BLOWS PAST THE DUEL for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit d12cb81c, 3 games, the switch on side B only, BLOWS PAST THE DUEL rows from side A only, new-turn rows from both sides in every game. The trial wrote no row, so the first 12 rounds were checked early: 6 rows, all from side A.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 07:09 to 07:38 UTC on 12-07. Every part started.

## Margin

| | VP a game |
|---|---|
| Blows past the duel on (A) against off (B) | **+2 ±24** |
| Pairs better / worse / even | 21 / 24 / 99 |
| Games won by A / lost | 139 / 149 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 739 | 735 | +4 |
| Objectives | 583 | 582 | +1 |
| General and Battle Standard | 40 | 42 | -3 |

## The rows (side A)

| | Count |
|---|---|
| BLOWS PAST THE DUEL rows | 53 |
| CHANGED (the pick turned) | 5 |

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,540 | 1,534 |
| Made contact | 1,100 | 1,112 |
| Hunts that came off (charged that target the next turn) | 460 | 454 |
| NOT AS PRICED lines | 557 | 539 |
| **Standing count:** set up twice running without charging | 290 (1.01 a game) | 280 (0.97) |
| **Standing count:** picks priced above twice the unit's own points | 621 (2.16 a game) | 629 (2.18) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 8.7 | 8.7 |
| A computer turn, 90th of 100 | 18.2 | 17.9 |
| Median plan | 1.4 | 1.4 |
| Plan seconds a game, median | 9.4 | 9.4 |

## What is not checked

- **Whether the 5 changed charges did as well as priced.** With so few, a 288 cannot show their worth; the 5 games could be looked at one by one.
- **The Unstable fix** in the same build is on for both sides, so it is not measured here.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/duel-288-2026-12-07/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, duel-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg commit f90526da20 (bd-* folders, all 288 games, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch, commit 525b34d.
