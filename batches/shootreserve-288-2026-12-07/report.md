# Shoot then Reserve Move, on against off: 288 games

**Verdict: no measurable effect, because the option is almost never taken.** With shoot then Reserve Move on, side A scored **-10 ±18 VP a game** against the same build with it off. The option was taken **24 times in 288 games**.

- **Who took it:** Skeleton Horse Archers 16 times, Sky Lantern 7, Skeleton Chariots once. Mounted Yeomen never.
- **What it was worth:** small, 2 to 4 VP each time by the price, for example "stands and shoots first, ~7.4 VP from where it stands v ~3.7 VP from the move's end, then makes this move as its Reserve Move".
- **121 of 144 pairs came out exactly even**; 9 better, 14 worse.
- **How many games could use it:** 43 of the 288 games have such a unit on side A (Skeleton Horse Archers 21, Sky Lantern 15, Skeleton Chariots 9, Mounted Yeomen 7, counted from the group charge games' army lists).
- **Thinking time is unchanged:** 8.7 s against 8.8 s for a typical computer turn.

## Set-up

- **Build:** 7b417dd0 (branch claude/project-thread-nx347l) = shoot then Reserve Move merged with best-priced move at d0899638. Suite 18,455 passed, 0 failed (build thread).
- **Both sides:** the new turn, simple pricing (the 64-name list), best-priced move and one-objective-later **on**, hunt on the list **off** (the coordinator's choice after hunt on the list came out at -100 ±52; the build thread had asked for it on).
- **Side B:** shoot-then-reserve-move off. This is the only difference between the sides.
- **Rules off:** 131 a round: 130 for both sides (the 129 plus HUNT ON THE LIST) plus SHOOT THEN RESERVE MOVE for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit 7b417dd0, 3 games, the switch on side B only, SHOOT THEN RESERVE MOVE rows from side A only, new-turn rows from both sides in every game. The trial (a pair with a Sky Lantern on side A) wrote no row, so the first 16 rounds were checked early: 5 rows, all from side A.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 07:45 to 08:04 UTC on 12-07. Every part started. My container restarted during the run; round 96 (part 48) was played again from the start.

## Margin

| | VP a game |
|---|---|
| Shoot then Reserve Move on (A) against off (B) | **-10 ±18** |
| Pairs better / worse / even | 9 / 14 / 121 |
| Games won by A / lost | 145 / 143 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 707 | 721 | -14 |
| Objectives | 563 | 558 | +6 |
| General and Battle Standard | 39 | 41 | -2 |

## The rows

| | A (on) | B (off) |
|---|---|---|
| SHOOT THEN RESERVE MOVE rows (all CHANGED) | 24 | 0 |
| BEST PRICED MOVE rows | 2,704 | 2,671 |

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,488 | 1,521 |
| Made contact | 1,076 | 1,096 |
| Hunts that came off (charged that target the next turn) | 429 | 438 |
| NOT AS PRICED lines | 552 | 572 |
| **Standing count:** set up twice running without charging | 304 (1.06 a game) | 299 (1.04) |
| **Standing count:** picks priced above twice the unit's own points | 704 (2.44 a game) | 724 (2.51) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 8.7 | 8.8 |
| A computer turn, 90th of 100 | 18.6 | 18.9 |
| Median plan | 1.4 | 1.4 |
| Plan seconds a game, median | 9.5 | 9.5 |

## What is not checked

- **Why the option is taken so rarely** when 43 games have a unit that could use it, and why Mounted Yeomen never took it.
- **The 23 pairs that differ** were not looked at; with 24 choices changed, the margin is a sign, not a size.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/shootreserve-288-2026-12-07/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, shootreserve-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg commit 624d87e51e (sr-* folders, all 288 games, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch, commit e001a7d.
