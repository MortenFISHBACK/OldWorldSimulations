# Herdstone hold odds, on against off: 288 games

**Verdict: no effect; it changes too little to show.** With Herdstone hold odds on, side A scored **-2 ±2 VP a game** against the same build with it off. **142 of 144 pairs came out exactly the same**; one pair was better and one worse.

- **Only 34 of the 288 games have a Herdstone on the table**, and the switch acts only in turns 5 and 6 of those.
- **HERDSTONE HOLD ODDS** wrote 61 rows on side A (27 in turn 5, 34 in turn 6) and turned the pick in 19. Where it turned, the hold was priced lower, for example "+53.4 VP v +124.5 VP instead of its share x (1 - half the chance of a winning charge)".
- **Thinking time is unchanged:** 8.7 s against 8.8 s for a typical computer turn.

## Set-up

- **Build:** 9f3bc9d9 (branch claude/project-thread-9zijdv), Q134 "1". Suite 18,444 passed, 0 failed (build thread). The cancelled Herdstone-by-odds build (0f208709) was not run.
- **Both sides:** the new turn and simple pricing (the 64-name list).
- **Side B:** herdstone-hold-odds off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus HERDSTONE HOLD ODDS for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit 9f3bc9d9, 3 games, the switch on side B only, HERDSTONE HOLD ODDS rows from side A only, new-turn rows from both sides in every game. The trial (Beastmen on both sides) wrote no row, so the first 24 rounds were checked early: 19 rows, all from side A.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 08:18 to 08:42 UTC on 12-07. Every part started.

## Margin

| | VP a game |
|---|---|
| Herdstone hold odds on (A) against off (B) | **-2 ±2** |
| Pairs better / worse / even | 1 / 1 / 142 |
| Games won by A / lost | 143 / 145 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 734 | 734 | 0 |
| Objectives | 589 | 590 | -1 |
| General and Battle Standard | 42 | 42 | 0 |

## The rows (side A)

| | Count |
|---|---|
| Games with a Herdstone on the table | 34 of 288 |
| HERDSTONE HOLD ODDS rows | 61 (turn 5: 27, turn 6: 34) |
| CHANGED (the pick turned) | 19 |

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,534 | 1,533 |
| Made contact | 1,102 | 1,102 |
| Hunts that came off (charged that target the next turn) | 442 | 442 |
| NOT AS PRICED lines | 538 | 536 |
| **Standing count:** set up twice running without charging | 267 (0.93 a game) | 267 (0.93) |
| **Standing count:** picks priced above twice the unit's own points | 592 (2.06 a game) | 599 (2.08) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 8.7 | 8.8 |
| A computer turn, 90th of 100 | 17.8 | 18.1 |
| Median plan | 1.4 | 1.4 |
| Plan seconds a game, median | 9.4 | 9.3 |

## What is not checked

- **Whether the 19 changed picks were right.** Only 2 games' scores moved, so a 288 cannot judge them; they could be looked at one by one.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/herdstone-288-2026-12-07/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, herdstone-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg commit b3b235999d (hh-* folders, all 288 games, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch, commit 24b90f3.
