# Move kinds, on against off: 288 games

**Verdict: a small gain that is not clear of the noise.** With move kinds on, side A scored **+58 ±44 VP a game** against the same build with it off. That is about 1.3 standard errors.

- Side A won 148 games and lost 140. Pairs better / worse / even: 70 / 61 / 13.
- The gain is mostly kills (+40 a game) and objectives (+15).
- **MOVE KINDS was picked 468 times on side A (1.6 a game):** 102 in set-up (the new move beat the best without it) and 366 in hunts.
- **Thinking time:** +0.3 s for a typical computer turn (8.6 s against 8.3 s, summed THINKING TIME rows).

## Set-up

- **Build:** 490a70f1 (branch claude/project-thread-s8iyq0) = main 8fee9c33 + move made as priced (3d856ca6) + move kinds. Full suite green on the branch: 18,366 (build thread).
- **Both sides:** the new turn, simple pricing (the 64-name list), move made as priced on.
- **Side B:** move-kinds off. This is the only difference between the sides.
- **Rules off:** 130 a round: 129 for both sides plus MOVE KINDS for side B only (@Opponent in rounds 1-48, @Mine in rounds 49-96).
- **Checked for every round by script (check_rounds.py):** all 96 passed: commit 490a70f1, 3 games, the switch on side B only, MOVE KINDS rows from side A only, new-turn rows from both sides in every game.
- **Games:** the same 144 pairs, seats and seeds as earlier batches. All 288 games ended at turn 6.
- **Run time:** 10:59 to 11:18 UTC on 12-06. Parts 1-47 ran in their own threads, and part 48 played in my container.

## Margin

| | VP a game |
|---|---|
| Move kinds on (A) against off (B) | **+58 ±44** |
| Pairs better / worse / even | 70 / 61 / 13 |
| Games won by A / lost | 148 / 140 |

| VP a game, by kind | A (on) | B (off) | A - B |
|---|---|---|---|
| Kills | 726 | 686 | +40 |
| Objectives | 581 | 566 | +15 |
| General and Battle Standard | 39 | 35 | +4 |

## The new moves (side A)

| New move kind | MOVE KINDS rows | then NOT AS PRICED |
|---|---|---|
| Lumbering pivot after a move | 172 | 35 |
| Turn about then move | 106 | 6 |
| Step sideways | 99 | 0 |
| Reform to face | 78 | 0 |
| Redress of the ranks | 7 | 0 |
| 90-degree wheel without a march | 6 | 0 |
| All | 468 | 41 |

Of the rows, 102 are set-up rows marked CHANGED and 366 are count-only hunt rows.

All NOT AS PRICED lines, any move: A 535, B 550.

## Counts (whole batch)

| | A | B |
|---|---|---|
| Charges declared | 1,563 | 1,501 |
| Made contact | 1,086 | 1,051 |
| Hunts that came off (charged that target the next turn) | 483 | 413 |
| **Standing count:** set up twice running without charging | 281 (0.98 a game) | 280 (0.97) |
| **Standing count:** picks priced above twice the unit's own points | 635 (2.20 a game) | 633 (2.20) |
| **Standing count:** a later job would have paid more | not countable | |

## Thinking time (cloud seconds)

| | A | B |
|---|---|---|
| A computer turn, median (THINKING TIME rows summed) | 8.6 | 8.3 |
| A computer turn, 90th of 100 | 17.1 | 16.9 |
| Median plan | 1.3 | 1.4 |
| Plan seconds a game, median | 8.9 | 9.1 |

## What is not checked

- **The pivot after a move ends NOT AS PRICED in 35 of 172 cases.** Why was not looked at.
- **Slowest turn:** the summed rows give a maximum of 203 s on side A against 131 s on side B. That is a single turn and was not opened. It may be summed twice.
- **Why kills rise.** No game was looked at by eye.
- **The sim findings were not read.**

## Where things are

- **Folder:** /mnt/project-files/movekinds-288-2026-12-06/. It holds merge-output.txt, extra-output.txt, check-rounds-output.txt, movekinds-output.txt, movekinds-not-as-priced-output.txt, trial.md, start-message.txt and scripts/.
- **Replays:** branch claude/project-thread-jn1klg commit e6b398449e (mv-* folders, now the batch on the site list).
- **Archive:** OldWorldSimulations, the same branch, commit fc4f2e0.
