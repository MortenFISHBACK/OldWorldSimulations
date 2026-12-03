# Block (step 5, job 5), on against off: 288 games

**Verdict: block loses.** With block on, side A scored **-58 ±28 VP a game** against the same build with it off. That is about 2.1 standard errors.

- It acts rarely: 126 BLOCK rows in 288 games (0.44 a game), and 78 of the 144 pairs came out exactly even. The loss sits in the other 66 pairs: 27 better, 39 worse.
- **One block in three was not made as priced:** 42 of the 126 BLOCK rows were followed by NOT AS PRICED.
- The loss is mostly kills: -45 a game. Objectives -9, General and Battle Standard -5.

## Set-up

- **Build:** 102e5ca0 (branch claude/project-thread-dkte66) = the block rule on the prepared landing head 67f56cba. This is not main as pushed (8fee9c33).
- **Both sides:** the new turn, simple pricing (the 64-name list), his answer by points on.
- **Side B:** block switched off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus BLOCK for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (scripts/check_rounds.py):** all 96 passed: commit 102e5ca0, 3 games, the switch on side B only, BLOCK rows from side A only, new-turn rows from both sides in every game.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 02:03 to 02:19 UTC. The coordinator sent parts 1-47; part 48 played in my container.

## Margin

| | VP a game |
|---|---|
| Block on (A) against off (B) | **-58 ±28** |
| Pairs better / worse / even | 27 / 39 / 78 |
| Games won by A / lost | 142 / 146 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 711 | 756 | -45 |
| Objectives | 574 | 583 | -9 |
| General and Battle Standard | 34 | 39 | -5 |

## The blocks (side A)

| | Count |
|---|---|
| BLOCK rows (all CHANGED the move) | 126 |
| followed by NOT AS PRICED for that BLOCK row | 42 |
| His charger the block was against, in his next turn: | |
| declared no charge | 88 |
| still charged the friend it was meant to save | 12 |
| charged the blocker | 10 |
| charged another unit | 16 |

"Declared no charge" is not the same as "the block worked": he may not have charged anyway.

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,484 | 1,526 |
| Made contact | 1,086 | 1,135 |
| **Standing count:** set up twice running without charging | 273 (0.95 a game) | 254 (0.88) |
| **Standing count:** picks priced above twice the unit's own points | 564 (1.96 a game) | 575 (2.00) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| Median plan | 1.2 | 1.2 |
| Slowest plan in a game, median | 2.6 | 2.5 |
| Plan seconds a game, median | 8.0 | 8.1 |

## What is not checked

- **Why 0.44 blocks a game cost 58 VP a game.** The loss is larger than the blocks alone seem to explain; side A also declared 42 fewer charges and made 49 fewer contacts. Whether that comes from the blockers themselves (units that would otherwise have charged later) or from elsewhere is not counted. No game was looked at by eye.
- **What the charger would have done without the block** cannot be read from these games.
- **Copy left (from the build's hand-over):** ChargerNextTurn's figure works out the same "his best charge next turn" without scoring steps and with its own reach. Which one stands is Morten's call.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/block-288-2026-12-03/. It holds merge-output.txt, block-output.txt, extra-output.txt, check-rounds-output.txt, trial.md, start-message.txt and scripts/ (block.py, check_rounds.py, extra.py).
- **Replays:** branch claude/project-thread-jn1klg, commit d7afbde809 (bk-* folders, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch, commit bc66425.
