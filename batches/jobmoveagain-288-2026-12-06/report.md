# Job move again (decide again), on against off: 288 games

**Verdict: no clear difference.** With job move again on, side A scored **+11 ±32 VP a game** against the same build with it off. That is well within the noise.

- **It acts about once a game:** 339 JOB MOVE AGAIN rows in 288 games (1.2 a game). 63 of the 144 pairs came out exactly even.
- **Moves not made as priced:** 392 on side A against 547 on side B.
- **It often misses again.** In 194 of the 339 cases, the same unit still ended NOT AS PRICED that turn after deciding again. The new plan is made part of the way, as designed: it decides again only once.
- **Thinking time:** +0.2 s for a typical computer turn (8.5 s against 8.3 s).

## Set-up

- **Build:** aceb27ab (branch claude/project-thread-gcd6pa), on main f474be06. Suite: 18,386 passed, 1 flaky failure that passes alone (build thread). Both sides have the move-made-as-priced fix (9mi26b landing c26432cc is in this build).
- **Both sides:** the new turn, simple pricing (the 64-name list).
- **Side B:** job-move-again off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus JOB MOVE AGAIN for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit aceb27ab, 3 games, the switch on side B only, JOB MOVE AGAIN rows from side A only, new-turn rows from both sides in every game.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** about 13:25 to 14:00 UTC on 12-06. Parts 1-47 ran in their own threads, and part 48 played in my container.

## Margin

| | VP a game |
|---|---|
| Job move again on (A) against off (B) | **+11 ±32** |
| Pairs better / worse / even | 44 / 37 / 63 |
| Games won by A / lost | 146 / 142 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 735 | 721 | +13 |
| Objectives | 579 | 584 | -6 |
| General and Battle Standard | 43 | 40 | +3 |

## What it chose instead (side A)

| Job that priced the move | Chose instead | Rows |
|---|---|---|
| Hunt | its HUNT to another spot | 240 |
| Hunt | the old list's move | 55 |
| Hunt | it stays | 20 |
| Hunt | its SET UP | 7 |
| Set up | its SET UP to another spot | 11 |
| Set up | it stays | 3 |
| Set up | the old list's move | 2 |
| Set up | its HUNT | 1 |
| **All** | | **339** |

Games by number of rows: 0 rows in 110 games, 1 in 84, 2 in 52, 3 in 25, 4 in 10, 5 in 6 and 6 in 1.

## Counts (whole batch)

| | A | B |
|---|---|---|
| NOT AS PRICED lines | 392 | 547 |
| Charges declared | 1,526 | 1,546 |
| Made contact | 1,085 | 1,125 |
| Hunts that came off (charged that target the next turn) | 456 | 438 |
| **Standing count:** set up twice running without charging | 270 (0.94 a game) | 278 (0.97) |
| **Standing count:** picks priced above twice the unit's own points | 609 (2.11 a game) | 628 (2.18) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 8.5 | 8.3 |
| A computer turn, 90th of 100 | 17.9 | 17.5 |
| Median plan | 1.4 | 1.4 |
| Plan seconds a game, median | 9.0 | 9.3 |

## What is not checked

- **Why 194 second plans also end short.** The build thread found 152 of the 194 were difficult terrain: the move list prices a move through a wood or lake at its whole Movement (SPOTS COUNT THE WOOD is built for it).
- **Side A made 40 fewer contacts** with 20 fewer charges declared. Why was not looked at.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/jobmoveagain-288-2026-12-06/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, jobmoveagain-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg commit ad1a3aae9e (ja-* folders, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch, commit 36ff924.
