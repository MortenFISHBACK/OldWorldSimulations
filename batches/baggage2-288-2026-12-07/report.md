# Baggage in two turns, on against off: 288 games

**Verdict: a small loss within the noise, from very few changed picks.** With baggage in two turns on, side A scored **-35 ±26 VP a game** against the same build with it off, about 1.3 standard errors. The rule changed only **9 picks in 288 games**, so most of the gap is likely chance in the 64 pairs that came out differently.

- **BAGGAGE IN TWO TURNS** wrote 330 rows on side A. In 307 a walk to the enemy train was left uncounted because it needed more than two turns, but the unit's pick stayed the same in 321 of the 330.
- **80 of 144 pairs came out exactly even**; 27 better, 37 worse.
- **Baggage trains destroyed:** 39 by side A against 46 by side B (about 6 VP a game).
- **Thinking time is unchanged:** 8.4 s for a typical computer turn on both sides.

## Set-up

- **Build:** 35c178c3 (branch claude/project-thread-pyoidt), on main 0bda69e1. Suite 18,449 passed, 0 failed (build thread).
- **Both sides:** the new turn and simple pricing (the 64-name list).
- **Side B:** baggage-in-two-turns off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus BAGGAGE IN TWO TURNS for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96). Side A is always the "on" side; the coordinator's wording named the sides the other way round, which measures the same thing.
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit 35c178c3, 3 games, the switch on side B only, BAGGAGE IN TWO TURNS rows from side A only, new-turn rows from both sides in every game.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 06:36 to 07:01 UTC on 12-07. Every part started.

## Margin

| | VP a game |
|---|---|
| Baggage in two turns on (A) against off (B) | **-35 ±26** |
| Pairs better / worse / even | 27 / 37 / 80 |
| Games won by A / lost | 147 / 141 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 732 | 737 | -5 |
| Objectives | 565 | 595 | -29 |
| General and Battle Standard | 41 | 42 | -1 |

| Objective points scored during the game (whole batch) | A | B |
|---|---|---|
| Baggage trains destroyed | 9,750 (39) | 11,500 (46) |
| Strategic locations | 49,200 | 49,800 |
| Hills | 10,900 | 10,400 |

The rest of the objectives gap (about 20 VP a game) is in the end-of-game scores, which these rows do not split.

## The rows (side A)

| | Count |
|---|---|
| BAGGAGE IN TWO TURNS rows | 330 |
| a walk to the train not counted (more than 2 turns) | 307 |
| CHANGED (the pick turned) | 9 |

Example: "walking to Opponent's baggage train not counted (~37.7 VP): it needs 7 of its turns, more than 2 | CHANGED: +68.9 VP v +60.4 VP".

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,541 | 1,525 |
| Made contact | 1,110 | 1,082 |
| Hunts on a baggage train | 103 | 112 |
| Hunts that came off (charged that target the next turn) | 441 | 446 |
| NOT AS PRICED lines | 545 | 548 |
| **Standing count:** set up twice running without charging | 270 (0.94 a game) | 260 (0.90) |
| **Standing count:** picks priced above twice the unit's own points | 606 (2.10 a game) | 606 (2.10) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 8.4 | 8.4 |
| A computer turn, 90th of 100 | 17.4 | 17.7 |
| Median plan | 1.3 | 1.3 |
| Plan seconds a game, median | 9.1 | 9.1 |

## What is not checked

- **How 9 changed picks lead to 64 pairs that differ.** Small changes early in a game can change every dice roll after it; the 9 games with a CHANGED row were not followed.
- **The end-of-game objective gap** (about 20 VP a game).
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/baggage2-288-2026-12-07/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, baggage2-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg commit be94178c1b (b2-* folders, all 288 games, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch, commit 77f98dc.
