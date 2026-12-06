# Spots count the wood, on against off: 288 games

**Verdict: the fix does what it is for; the score does not move beyond the noise.** With it on, side A scored **-23 ±30 VP a game** against the same build with it off, which is under one standard error.

- **Moves not made as priced** were 208 on side A against 368 on side B. Those cut short by difficult terrain fell from 187 to 28.
- **Job move again rows** were 223 against 343. Units still short after deciding again fell from 188 to 47, and those still short because of terrain from 167 to 22.
- **SPOTS COUNT THE WOOD** wrote 311 rows on side A, about one a game. Each is a hunt or set-up spot priced with the Movement the wood allows.
- **Thinking time is unchanged:** 8.3 s against 8.4 s for a typical computer turn.

## Set-up

- **Build:** ba938957 (branch claude/project-thread-gcd6pa). That is main 0bda69e1 plus JOB MOVE AGAIN and its "after a turn" fix, plus SPOTS COUNT THE WOOD. Suite on bf2f3faa (same code): 18,447 passed, 1 flaky (build thread).
- **Both sides:** the new turn, simple pricing (the 64-name list), job move again, and move made as priced.
- **Side B:** spots-count-the-wood off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus SPOTS COUNT THE WOOD for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit ba938957, 3 games, the switch on side B only, SPOTS COUNT THE WOOD rows from side A only, and new-turn rows from both sides in every game.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 16:35 to 18:50 UTC on 12-06. Nine parts (36-41, 43, 44, 46) started late: my container had marked them as its own and was then blocked by a stuck build process.

## Margin

| | VP a game |
|---|---|
| Spots count the wood on (A) against off (B) | **-23 ±30** |
| Pairs better / worse / even | 39 / 50 / 55 |
| Games won by A / lost | 144 / 144 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 731 | 749 | -18 |
| Objectives | 569 | 572 | -3 |
| General and Battle Standard | 42 | 44 | -2 |

## Moves made as priced

| | A (on) | B (off) |
|---|---|---|
| SPOTS COUNT THE WOOD rows (all CHANGED) | 311 | 0 |
| NOT AS PRICED lines | 208 | 368 |
| of them, MOVE SHORT WHY names difficult terrain | 28 | 187 |
| JOB MOVE AGAIN rows | 223 | 343 |
| of those units, still NOT AS PRICED that turn | 47 | 188 |
| of those, difficult terrain | 22 | 167 |

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,527 | 1,588 |
| Made contact | 1,113 | 1,143 |
| Hunts that came off (charged that target the next turn) | 463 | 447 |
| **Standing count:** set up twice running without charging | 296 (1.03 a game) | 273 (0.95) |
| **Standing count:** picks priced above twice the unit's own points | 627 (2.18 a game) | 616 (2.14) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 8.3 | 8.4 |
| A computer turn, 90th of 100 | 18.0 | 18.2 |
| Median plan | 1.3 | 1.3 |
| Plan seconds a game, median | 8.9 | 8.8 |

## What is not checked

- **Why side A declared 61 fewer charges** and made 30 fewer contacts. A unit that now sees it falls 1" short in a wood may simply not go. Whether that costs or saves VP was not looked at.
- **The 28 terrain cases still left on side A** were not opened.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/wood-288-2026-12-06/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, wood-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg (wd-* folders), commit to follow.
- **Archive:** OldWorldSimulations, the same branch, commit to follow.
